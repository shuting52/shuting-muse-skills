

# ASCS 免费节点自建

## Purpose

在 ASCS Cloud 免费 IPv6 微实例上部署一套个人代理节点：VLESS+WS+TLS（经 Cloudflare 隧道，客户端无 IPv6 也可用）+ Hysteria2（UDP/QUIC 直连，需客户端有 IPv6），IPv4 出站经 Cloudflare WARP。最终交付一条可导入 Shadowrocket / v2rayN / v2rayNG / NekoBox 的订阅 URL。

架构：

```
客户端 ──VLESS+WS+TLS──▶ Cloudflare ──隧道──▶ cloudflared ─▶ Xray(只听 127.0.0.1) ─▶ 互联网
客户端 ──Hysteria2(UDP/QUIC)──▶ 服务器 IPv6:443 ─▶ Xray ─▶ 互联网
```

## Operating Rules（铁律，先读）

1. **只为正在对话的这个人建**：用 TA 本人的邮箱注册 TA 本人的 ASCS 账号。不批量注册、不替别人代注册、不转售。
2. **合规前置**：注册前让用户自己读一遍 ASCS 可接受使用政策（https://cloud.ascsonoway.com/aup/）并明确确认；同时提醒：在用户所在地区使用代理可能有法律风险，由用户自行判断。两项都确认后才动手。
3. **密钥隔离**：UUID、WS 路径、HY2 密码、订阅随机路径、Cloudflare 隧道令牌、服务器密码——只出现在服务器或安全表单里，绝不发到聊天、不写进公开文档。订阅 URL 含密钥，只私下发给用户本人。
4. **失败预算**：每一步失败重试两次仍不行就停，把现象告诉用户，问下一步，不硬闯。
5. 安装脚本全文在 `references/setup.sh`。脚本经 GitHub 镜像下载 Xray / Hysteria2 / wgcf / cloudflared 并逐个校验 SHA256；镜像失效可换另一个 GitHub 镜像前缀，但**必须保留哈希校验**。

## Workflow

### 第 1 步：注册 ASCS 并领取免费实例

1. 浏览器打开 https://cloud.ascsonoway.com/ ，用用户本人的邮箱注册（密码走安全保管处，不贴聊天）。邮箱验证码向用户索取或从已连接的邮箱里读。
2. 进入 Micro Instances，领取 Free 套餐（$0，无需信用卡），系统选 Debian 13。
3. 等实例从 Pending 变成 Running（通常几分钟到半小时）。在 My Servers 记下：实例名、IPv6 地址、SSH 用户名和密码。
4. 告诉用户：免费实例约每 30 天需在面板确认仍在使用，否则被回收。建议设 25 天一次的提醒（可用 cron）。

> 2026-10-12 实测更新：Micro Instances 部署流程第 2 步（Choose Plan）已无 $0 免费档，最低为 i7 Micro Nano $3.08 CAD/月；各 plan 另有 14 天试用但要点 "Start Free Trial" 跳 Stripe 绑付款方式。页面顶部有 "Restocking hardware — some plans temporarily sold out" 横幅，免费档疑似暂时下架/售罄。动手前先让用户确认第 2 步有无免费档；若无，按用户选择处理（等补货 / 接受付费 / 换替代方案），切勿擅自点 Start Free Trial。

### 第 2 步：在网页控制台里安装

ASCS 实例多半没法从 IPv4 网络 SSH，用面板 Console 按钮打开网页终端。

1. 用实例用户名密码登录，`sudo -i` 切 root。
2. 网页控制台粘贴大段文字可能丢字符：能用 SSH 就用 SSH（需一台有 IPv6 的机器）；只能用控制台时分几段粘贴，粘完用 `wc -c /root/setup.sh` 对字符数、`bash -n /root/setup.sh` 查语法再运行。把 `references/setup.sh` 写入 `/root/setup.sh` 后执行 `bash /root/setup.sh`。所有密钥在服务器本地随机生成，存 `/etc/proxy/env`（600）。
3. 预期输出：`XRAY_CONFIG_OK`、四个服务 `active`、`HY2_TEST google: 204`、最后一行 `SUB_URL=https://xxxx.trycloudflare.com/<随机>/sub` 和 `DONE`。
4. 这个 SUB_URL 是临时订阅，可先给用户用。注意：**临时隧道每次重启域名都会变**。

### 第 3 步（推荐）：换成固定域名

需要用户有一个已接入 Cloudflare 的域名（NS 改到 Cloudflare，状态 Active）。

1. 用户在 Cloudflare 后台 Zero Trust → Networks → Tunnels 新建隧道（类型 Cloudflared），加 Public Hostname：如 `node.<域名>`，Service 填 `HTTP` + `127.0.0.1:10086`。
2. 页面给出的隧道令牌**只在服务器控制台使用**，不经过聊天。若能操作用户浏览器，直接从页面复制到控制台。
3. 服务器 root 执行（`<HOST>` 换实际域名；令牌在提示时粘贴，不显示、不进进程列表）：

```bash
systemctl disable --now cfquick
read -rs -p "粘贴隧道令牌后回车: " T; echo "TUNNEL_TOKEN=$T" > /etc/proxy/cftoken; chmod 600 /etc/proxy/cftoken; unset T
cat > /etc/systemd/system/cfnamed.service <<EOF
[Unit]
Description=Cloudflare named tunnel
After=network-online.target xray.service
[Service]
EnvironmentFile=/etc/proxy/cftoken
ExecStart=/usr/local/bin/cloudflared tunnel --no-autoupdate --edge-ip-version 6 run
Restart=always
RestartSec=5
[Install]
WantedBy=multi-user.target
EOF
echo "<HOST>" > /etc/proxy/host
python3 /etc/proxy/gen.py
systemctl daemon-reload && systemctl enable --now cfnamed
. /etc/proxy/env; echo "SUB_URL=https://<HOST>/$S/sub"
```

4. 等 Cloudflare 后台隧道显示 Healthy，打开新 SUB_URL 应返回一串 base64。

### 第 4 步：验证

- 服务器执行 `curl -s -o /dev/null -w '%{http_code}\n' -x socks5h://127.0.0.1:10808 https://github.com` 应为 200（验证出站与 WARP）。
- 打开 SUB_URL 应返回 base64；用户在客户端导入后，对 `ASCS-VLESS-CF` 做连通性测试再打开 google.com —— 这才是 VLESS 经 Cloudflare 的真正端到端测试。
- HY2 在第 2 步已本机自测；用户网络没有 IPv6 时 HY2 不通属正常。

### 第 5 步：交付

- 客户端：iPhone/Mac 用 Shadowrocket，Windows 用 v2rayN，Android 用 v2rayNG 或 NekoBox。添加"订阅"，粘贴 SUB_URL，更新后出现 `ASCS-VLESS-CF` 和 `ASCS-HY2`。
- 告诉用户：没有 IPv6 就用 VLESS-CF；订阅地址别公开；每 30 天去 ASCS 面板续期；免费服务器没有 SLA。

## Output Contract

- 交付物只有一条：SUB_URL（私下发给用户本人）。
- 附带说明：两个节点的适用网络条件（VLESS-CF 全网可用 / HY2 需客户端 IPv6）、30 天续期提醒、订阅保密提醒。

## 维护命令（服务器 root）

- 看状态：`systemctl status xray hysteria subweb cfnamed`
- 重生成订阅：`python3 /etc/proxy/gen.py && systemctl restart xray hysteria`
- 换全部密钥：`rm /etc/proxy/env && bash /root/setup.sh`（已配固定域名时不会再启用临时隧道；订阅随机路径会变，用最后输出的新路径重新发用户）

## 已知坑位（审稿补记）

1. **脚本强依赖 systemd**：全程 `systemctl`。若实例是无 systemd 的容器，需改写为前台进程 / supervisor 方案，届时停下来问用户。
2. **SUB_URL 打印时机**：主脚本 `sleep 25` 后即打印 SUB_URL，但 `qt.sh` 最多等 120 秒才拿到 trycloudflare 域名；首次打印的域名可能为空。以 `cat /etc/proxy/host` 有值为准，域名出来后 SUB_URL 才有效。
3. **WS 路径编码**：`gen.py` 用 `urlencode` 生成订阅，`path` 会被编码为 `%2F…` 形式，主流客户端可正常解码；若某客户端连不上，先手动把 path 改回 `/` 开头再试。
4. **版本号写死**：Xray / Hysteria2 / wgcf / cloudflared 的版本号与 SHA256 绑定，版本旧了要同步更新下载地址和哈希。
5. **HY2 自签证书**（`insecure=1`）：抗中间人能力弱于 VLESS-CF；对安全性敏感的流量优先走 VLESS-CF。
6. **WARP 注册可能失败**：`wgcf register` 失败时脚本继续但 IPv4 出站不可用，第 4 步的 github 测试会挂；此时先按失败预算停下来排查，不要跳过验证直接交付。
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
