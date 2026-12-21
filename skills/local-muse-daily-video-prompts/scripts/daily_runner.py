#!/usr/bin/env python3
"""离线每日选题：python3 daily_runner.py [YYYY-MM-DD] [--save]
从 themes.json 选出与 history.jsonl 不重复的组合，按模板输出提示词骨架（细节交给 Muse 扩写）。
安装位置：scripts/daily_runner.py，themes.json / history.jsonl 在 Skill 根目录；
为兼容原包平铺布局，也支持脚本同目录下有 themes.json 的情况。
"""
import json, random, sys, datetime as dt, os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# 优先脚本同目录（原包平铺），其次 Skill 根目录（scripts 的上一级）
CANDIDATES = [SCRIPT_DIR, os.path.dirname(SCRIPT_DIR)]
H = next((d for d in CANDIDATES if os.path.exists(os.path.join(d, 'themes.json'))), SCRIPT_DIR)

args = [a for a in sys.argv[1:] if not a.startswith('--')]
day = args[0] if args else (dt.datetime.utcnow() + dt.timedelta(hours=8)).strftime('%Y-%m-%d')
T = json.load(open(f'{H}/themes.json', encoding='utf-8'))
hist = []
if os.path.exists(f'{H}/history.jsonl'):
    hist = [json.loads(l) for l in open(f'{H}/history.jsonl', encoding='utf-8') if l.strip()]
D = dt.date.fromisoformat(day)

def within(n):
    return [h for h in hist if 0 <= (D - dt.date.fromisoformat(h['date'])).days < n]

r14, r7 = within(14), within(7)
last = [h['category'] for h in sorted(hist, key=lambda h: h['date'])[-2:]]
rnd = random.Random(day)
for _ in range(5000):
    cat = rnd.choice(['跳舞', '日常Vlog'])
    if len(last) == 2 and last[0] == last[1] == cat:
        continue
    dance = cat == '跳舞'
    theme = rnd.choice(T['dance_themes' if dance else 'vlog_themes'])
    scene = rnd.choice(T['scenes'])
    outfit = rnd.choice(T['outfits'])
    if any(h['theme'] == theme and h['scene'] == scene for h in r14):
        continue
    if any(h['scene'] == scene or h['outfit'] == outfit for h in r7):
        continue
    break
cam = rnd.choice(T['cameras_dance' if dance else 'cameras_vlog'])
light = rnd.choice(T['lights'])
mood = rnd.choice(T['moods'])
title = f'{scene}·{theme}'
rec = {"date": day, "title": title, "category": cat, "theme": theme, "outfit": outfit,
       "scene": scene, "camera": cam, "mood": mood,
       "music": "卡点" if dance else "轻音乐环境音", "duration": "10.00"}
print(f"""📅 {day}｜{title}
标签：#{cat} #{mood} #{scene}
建议时长：10.00秒｜比例：{'16:9' if dance else '9:16'}｜参考图：大头照 + 三视图
---
请按 SYSTEM_PROMPT 的结构，把下面的设定扩写成完整 Muse 中文提示词：
类别：{cat}｜主题：{theme}｜场景：{scene}｜服装：{outfit}｜机位：{cam}｜光线：{light}｜情绪：{mood}
---
历史记录：{json.dumps(rec, ensure_ascii=False)}""")
if '--save' in sys.argv:
    open(f'{H}/history.jsonl', 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + '\n')
    print('已追加 history.jsonl')
