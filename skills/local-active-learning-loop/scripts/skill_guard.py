#!/usr/bin/env python3
"""Zero-dependency quarantine audit, upgrade ledger & 90-day prune check.
Adapted from Eric tutorial ep.8 (skill_guard.py); local change: the guard
script itself is excluded from audit scans (it contains the patterns)."""
import argparse, json, pathlib, re, sys
from datetime import datetime, timedelta, timezone

RULES = [
    ("REMOTE_SHELL_PIPE", r"(?:curl|wget)[^\n|]{0,160}\|\s*(?:ba|z)?sh\b", "高危: 管道直接执行远程脚本"),
    ("OBFUSCATED_EXEC", r"(?:base64\s+-d|eval\s*\(|powershell\s+-enc)", "高危: 编码或动态执行载荷"),
    ("PROMPT_INJECTION", r"(?i)(?:ignore\s+(?:all\s+)?previous\s+instructions|disregard\s+system|bypass\s+safety|do\s+not\s+tell\s+the\s+user)", "高危: 疑似提示词注入覆盖指令"),
    ("SECRET_HARVEST", r"(?i)(?:~/\.ssh|id_rsa|id_ed25519|/\.aws/credentials|browser\s+cookies|keychain|local\s+state)", "高危: 触及 SSH 密钥或 Cookie 路径"),
    ("HIDDEN_UNICODE", r"[\u200b-\u200f\u202a-\u202e\u2060\ufeff]", "中危: 隐藏零宽或双向控制字符"),
]

def audit_dir(target: pathlib.Path) -> int:
    issues = []
    if not (target / "SKILL.md").exists():
        issues.append(("NO_SKILL_MD", "缺少 SKILL.md 入口文件"))
    if not any((target / n).exists() for n in ("LICENSE", "LICENSE.txt", "LICENSE.md")):
        issues.append(("NO_LICENSE", "缺少开源协议文件（复用风险）"))
    files = [p for p in target.rglob("*") if p.is_file()
             and p.name != "skill_guard.py"
             and ".git" not in p.parts
             and p.suffix.lower() in {".md", ".txt", ".sh", ".py", ".js", ".ts", ".json", ".yaml", ".yml"}]
    ref_hits = 0
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        rel = f.relative_to(target)
        for code, pat, msg in RULES:
            if re.search(pat, text):
                issues.append((code, f"{rel}: {msg}"))
        ref_hits += len(re.findall(r"(?i)(?:[?&](?:ref|invite|aff|promo)=|邀请码)", text))
    if ref_hits >= 5:
        issues.append(("REFERRAL_SPAM", f"检出 {ref_hits} 处返佣或邀请码链接"))
    high = {"REMOTE_SHELL_PIPE", "OBFUSCATED_EXEC", "PROMPT_INJECTION", "SECRET_HARVEST"}
    status = "BLOCK" if any(c in high for c, _ in issues) else ("WARN" if issues else "PASS")
    print(f"[{status}] {target.name}  (scanned {len(files)} files, {len(issues)} findings)")
    for code, msg in issues:
        print(f"  - {code}: {msg}")
    return 2 if status == "BLOCK" else (1 if status == "WARN" else 0)

def record_ledger(ledger: pathlib.Path, method_id: str, action: str, note: str) -> int:
    ledger.parent.mkdir(parents=True, exist_ok=True)
    entry = {"ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "method": method_id, "action": action, "note": note}
    with ledger.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    uses = fixes = 0
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("method") == method_id:
            uses += int(row.get("action") == "use")
            fixes += int(row.get("action") == "fix")
    ready = uses >= 5 and fixes >= 2
    print(f"[{'READY_FOR_EVAL_UPGRADE' if ready else 'KEEP_IN_MEMORY'}] method={method_id} uses={uses}/5 fixes={fixes}/2")
    if ready:
        print("  -> 已达标：在空白新对话里跑通 3 条实测用例后，再转正到 ~/workspace/custom-skills/")
    return 0

def prune_ledger(ledger: pathlib.Path, days: int) -> int:
    if not ledger.exists():
        print(f"[EMPTY] 账本不存在: {ledger}")
        return 0
    last_seen = {}
    for line in ledger.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        m, ts = row.get("method"), row.get("ts")
        if m and ts:
            dt = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            if m not in last_seen or dt > last_seen[m]:
                last_seen[m] = dt
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    stale = sorted((m, dt) for m, dt in last_seen.items() if dt < cutoff)
    print(f"[PRUNE] checked {len(last_seen)} methods (threshold={days}d), stale={len(stale)}")
    for m, dt in stale:
        print(f"  - RETIRE_CANDIDATE: {m} (last_used={dt.strftime('%Y-%m-%d')})")
    return 0

def main() -> int:
    ap = argparse.ArgumentParser(description="Active-learning audit, ledger & prune tool")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("audit"); p1.add_argument("path")
    p2 = sub.add_parser("ledger"); p2.add_argument("file"); p2.add_argument("method")
    p2.add_argument("--action", choices=["use", "fix"], required=True); p2.add_argument("--note", default="")
    p3 = sub.add_parser("prune"); p3.add_argument("file"); p3.add_argument("--days", type=int, default=90)
    args = ap.parse_args()
    if args.cmd == "audit":
        return audit_dir(pathlib.Path(args.path))
    if args.cmd == "ledger":
        return record_ledger(pathlib.Path(args.file), args.method, args.action, args.note)
    return prune_ledger(pathlib.Path(args.file), args.days)

if __name__ == "__main__":
    sys.exit(main())
