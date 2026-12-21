# VoiceStudio 安装与声音克隆

## Purpose

在无 GPU、无界面的 Linux 服务器上，从 GitHub 源码安装 VoiceStudio（本地版 ElevenLabs 替代品）后端，下载 OmniVoice 模型，用一段录音克隆声音，并把文字生成配音 MP3。免费，无需注册。

项目：https://github.com/debpalash/VoiceStudio（AGPL-3.0）
默认模型：k2-fsa/OmniVoice（2.4 GB，CC-BY-NC，**仅限非商业用途**）
环境：Linux（x86_64 或 aarch64），CPU 可跑；需要约 15 GB 可用磁盘（模型安装要求 3 GB + 10 GB 余量）

## 一、安装

以下命令以 `BASE=/workspace/work` 为持久目录，可换成你自己的路径。

### 1. 系统依赖
```bash
sudo apt-get update
sudo apt-get install -y build-essential pkg-config git ffmpeg curl
# 安装 uv（Python 包管理器），已安装可跳过
curl -LsSf https://astral.sh/uv/install.sh | sh
```
> 坑 1：没有 C 编译器时，依赖 `sphn`（demucs 引入）会报 `linker cc not found`。

### 2. 下载源码
```bash
export BASE=/workspace/work
cd $BASE
git clone --depth 1 https://github.com/debpalash/VoiceStudio.git
```

### 3. 安装 Python 依赖（CPU 版 PyTorch，约 4 分钟）
```bash
cd $BASE/VoiceStudio
export UV_CACHE_DIR=$BASE/.uvcache
export UV_PYTHON_INSTALL_DIR=$BASE/.uvpython
export CMAKE_POLICY_VERSION_MINIMUM=3.5
uv sync --locked --no-group cuda --group cpu
uv run --no-sync python scripts/setup.py   # "CUDA probe failed" 警告可忽略
```
> 坑 2：`sphn` 编译报 `Compatibility with CMake < 3.5 has been removed` → 设 `CMAKE_POLICY_VERSION_MINIMUM=3.5`。
> 坑 3：Python 默认装在 `~/.local/share/uv`，若家目录不持久，重启后 venv 变空壳（报 `No module named fastapi`）→ 用 `UV_PYTHON_INSTALL_DIR` 放到持久盘。

### 4. 启动脚本
保存为 `$BASE/start-voicestudio.sh`：
```sh
#!/bin/sh
BASE=/workspace/work
cd $BASE/VoiceStudio
export UV_CACHE_DIR=$BASE/.uvcache
export UV_PYTHON_INSTALL_DIR=$BASE/.uvpython
export OMNIVOICE_DATA_DIR=$BASE/voicestudio-data
export OMNIVOICE_ANALYTICS_DISABLED=1
export HF_HOME=$BASE/hf
mkdir -p "$HF_HOME" "$OMNIVOICE_DATA_DIR"
exec uv run --no-sync uvicorn main:app --app-dir backend --host 127.0.0.1 --port 3900
```
```bash
chmod +x $BASE/start-voicestudio.sh
```
> 坑 4：模型缓存默认在 `~/.cache/huggingface`，空间不足时安装会被拒（"needs 13.0 GB total"）→ 用 `HF_HOME` 放到大盘。

### 5. 启动并检查
```bash
( $BASE/start-voicestudio.sh > $BASE/vs-backend.log 2>&1 & )
# 每 5 秒查一次，约 60–90 秒后变为 ok
curl -s localhost:3900/health
# {"status":"ok","device":"cpu","version":"0.5.7"}
```
> 停止服务：`pgrep -af uvicorn` 找到 pid 后 `kill <pid>`。不要用 `pkill -f uvicorn`，它可能连当前 shell 一起杀掉。

### 6. 下载模型（先确认许可可接受）
```bash
curl -s -X POST localhost:3900/models/install \
  -H 'Content-Type: application/json' -d '{"repo_id":"k2-fsa/OmniVoice"}'
curl -s localhost:3900/models/install/status     # jobs 为空即结束
curl -s localhost:3900/models | grep -o '"repo_id":"k2-fsa/OmniVoice"[^}]*"installed":[a-z]*'
```
国内网络访问 HuggingFace 可能需要代理。

### 7. 接受模型许可
第一次生成会返回 403 `model_licence_required`，返回体里带每个模型的 `fingerprint`。确认非商用后：
```bash
curl -s -X POST localhost:3900/models/licenses/accept -H 'Content-Type: application/json' \
  -d '{"repo_id":"k2-fsa/OmniVoice","fingerprint":"<返回的 fingerprint>","accepted":true}'
curl -s -X POST localhost:3900/models/licenses/accept -H 'Content-Type: application/json' \
  -d '{"repo_id":"eustlb/higgs-audio-v2-tokenizer","fingerprint":"<返回的 fingerprint>","accepted":true}'
```

### 8. 试听（默认声音）
```bash
curl -s -X POST localhost:3900/v1/audio/speech -H 'Content-Type: application/json' \
  -d '{"model":"omnivoice","input":"你好，VoiceStudio 已经装好了。","voice":"alloy","language":"zh","response_format":"mp3"}' \
  -o test.mp3
```
这是 OpenAI 兼容接口，5 秒音频在 2 核 CPU 上约 1 分钟。

## 二、克隆声音

### 1. 录音
- 10–20 秒，安静环境，只有一个人说话，mp3 / m4a / wav 均可
- 照稿念，方便提供准确原文。示例稿：
  > 大家好，我是某某人。今天天气不错，我想和你聊聊最近的新鲜事。你有没有发现，人工智能变得越来越聪明了？其实只要愿意学，每个人都能跟上。
- **只克隆你本人或已获授权的声音**

### 2. 转码
```bash
ffmpeg -y -i 录音.m4a -ac 1 -ar 24000 ref.wav
```

### 3. 建声音档案
```bash
curl -s -X POST localhost:3900/profiles \
  -F name="某某人的昵称" -F ref_audio=@ref.wav \
  -F "ref_text=<录音里说的原话>" -F language=zh
# 返回 {"id":"a097b7ad", ...}，记下 id
```

## 三、生成配音
```bash
curl -s -m 1100 -X POST localhost:3900/generate \
  -F profile_id=<档案 id> -F language=zh \
  -F "text=要念的文字" -o out.wav
ffmpeg -y -i out.wav -b:a 128k out.mp3
```
- CPU 上约 10 秒音频要 4–6 分钟，命令放后台跑；长稿建议分段
- 输出带 VoiceStudio 的音频水印

## 四、常用接口

| 用途 | 接口 |
|---|---|
| 健康检查 | `GET /health` |
| 全部接口文档 | `GET /openapi.json` |
| 模型列表 / 安装 / 进度 | `GET /models`、`POST /models/install`、`GET /models/install/status` |
| 接受许可 | `POST /models/licenses/accept` |
| 声音档案 | `GET/POST /profiles` |
| 克隆声音生成 | `POST /generate`（multipart，带 profile_id） |
| OpenAI 兼容 TTS | `POST /v1/audio/speech` |
| MCP 服务 | `/mcp` |

## 规则（铁律）

- 下载任何新模型前，先说明大小和许可并征得同意
- OmniVoice 权重为 CC-BY-NC：**生成内容不可商用**
- 分析统计默认关闭（`OMNIVOICE_ANALYTICS_DISABLED=1`）
- 只克隆用户本人或已获授权的声音，不碰他人声音
