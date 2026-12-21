# Colab RVC Singing — AI 唱歌干声直出技能（Agent Skill + 一键 Colab GPU）

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/x-half/colab-rvc-singing/blob/main/resources/colab_rvc_singing_direct.ipynb)

一个面向 AI Agent（Antigravity / Claude Code / Cursor 等）与 Google Colab GPU 的**一站式 RVC 唱歌干声直出技能套件**：把你自己（或已获授权）的说话/人声 RVC 模型接入插槽，自动完成导唱洗干、防破音定调、去气声提实声与推理，直接输出棚录感纯唱歌干声（WAV）与可选伴奏试听（MP3）。

> 核心思路：把“唱功、节奏与旋律”交给**三步洗干的干净导唱**，把“音色”交给 **Applio RVC v2**，配合 RMVPE 防破音自动定调与 `soxr_vhq` 精准重采样，彻底解决常见 AI 翻唱里**副歌和声破音、盲目 `+12` 变尖、说话模型气声过重、重采样快进脱拍**四大工程痛点。

---

## 核心特性

1. **三步 UVR 洗干导唱（彻底防副歌破音）**
   - `UVR-MDX-NET-Voc_FT` 分离伴奏与人声 → `UVR-DeEcho-DeReverb` 去除混响拖尾 → `5_HP-Karaoke-UVR` 剥离副歌叠轨和声，确保送入 RVC 的是干净单声道主唱。
2. **RMVPE 音高测算 + 防破音自动定调**
   - 先实测导唱中位音高（`median`）与高音分位（`p95`），对照目标音色舒适区自动定调，**杜绝男声导唱盲目 `+12` 半音导致的高音变尖破音**。
3. **两套实测风格预设（直击说话模型气声痛点）**
   - `natural_gentle`（自然柔和）：适合与目标音色同性别、唱腔干净的抒情导唱，原调零变调直出，配伴奏自然贴耳；
   - `solid_debreathed`（实声去气声）：导唱去换气门限 + 实音核心增强 + 低 `index_rate`（`0.25`）+ `protect=0.5` + 输出高频嘶声微压，把气声很重的导唱与偏轻柔的说话底子也能唱实。
4. **内置两大底层 Bug 防护**
   - 强制 `resample_sr=0` 按模型原生采样率写出，再用 `soxr_vhq` 转 44.1kHz，彻底规避直接传 `44100` 导致的 10.25% 变速脱拍问题；
   - 包装 `faiss.read_index` 支持中文/非 ASCII 路径读取，杜绝 `.index` 静默失效。
5. **全插槽化设计**
   - 换歌只改 `SONG_PATH` / `CLIP_START` / `CLIP_DURATION`；
   - 换音色模型只需在 `resources/voice_profiles.json` 与 Colab 顶部 `CONFIG` 填入 `VOICE_ID`、`MODEL_PTH`、`MODEL_INDEX`、`TARGET_F0_HZ`。

---

## 目录结构

```text
colab-rvc-singing/
├── SKILL.md                                  # 主技能协议（含 YAML frontmatter，Agent 自动发现）
├── README.md                                 # 项目说明与快速开始
├── resources/
│   ├── colab_rvc_singing_direct.ipynb        # 一键导入 Colab GPU 运行的直出笔记本
│   └── voice_profiles.json                   # 通用音色插槽注册表（自定义音色 + 女声/男声模板）
└── references/
    ├── prompt-templates.md                   # 可直接复制给其他 Agent 的定制化提示词库
    └── pipeline-and-troubleshooting.md       # 声学原理、实测基准与听感返修对照表
```

---

## 快速开始

### 方式 1：交给任意 AI Agent 自动执行
将本仓库放入智能体技能目录（例如工作区 `.agents/skills/colab-rvc-singing/` 或全局 `~/.gemini/config/skills/colab-rvc-singing/`），然后直接套用 [references/prompt-templates.md](./references/prompt-templates.md) 中的提示词模板：

> “按 `colab-rvc-singing` 技能，用我的 Google Colab 跑 `my_voice` 模型唱 `songs/demo_song.mp3`（从 30 秒起截 60 秒），出实声去气声版纯干声与伴奏试听。”

### 方式 2：点击顶部 Open In Colab 徽章一键直出
1. 在 Google Drive 创建目录 `/content/drive/MyDrive/rvc_singing/`，放入：
   - `models/my_voice/your_model.pth` 与 `models/my_voice/your_model.index`（你自己的或已获授权的 RVC 模型）
   - `songs/demo_song.mp3`（你的导唱或原曲音频）
2. 点击顶部 **Open In Colab** 徽章，将运行时切到 **T4 GPU**；
3. 只修改 Cell 2 的 `CONFIG` 插槽，点击 **全部运行（Run all）**，约 2～4 分钟后成品自动保存到 `MyDrive/rvc_singing/outputs/`，且笔记本末尾内置试听播放器。

---

## 合规与伦理使用声明（Ethical & Authorized Use）

本仓库仅包含开源 Agent 技能协议、参数配置模板与 Colab 自动化脚本，**不包含任何模型权重文件、语音训练数据或受版权保护的歌曲音频**。

使用本工具时请务必遵守所在地区法律法规与平台规则：
- 仅使用**您本人录制的声音**、**已取得声音权人明确书面授权的声音**或**开源可商用音色库**进行推理；
- 严禁未经授权克隆他人声音用于商业变现、冒充他人或发布侵权/违规内容；
- 公开发布音频作品时，请确保导唱、词曲及伴奏均拥有合法版权或使用无版权/原创伴奏。
