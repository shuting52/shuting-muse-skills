---
name: colab-rvc-singing
description: >-
  指导 Agent 通过用户的 Google Colab GPU 笔记本（或内置一键 Colab 笔记本）将任意导唱/歌曲转换为目标 RVC 音色的纯唱歌干声与伴奏试听。
  内置三步 UVR 洗干导唱（分伴奏 + 去混响 + 剥和声）、RMVPE 防破音自动定调、两套实测风格预设（自然柔和 / 实声去气声）及完整音色/歌曲/Colab 插槽。
  当用户要求“用某个 RVC 音色模型唱某首歌”“把说话模型转成唱歌干声”“用 Colab 跑 RVC 翻唱/出干声”“换一首歌或换音色出干声”时激活本技能。
---

# SKILL：Colab RVC 唱歌干声直出工作流（全插槽化 · 可换歌 / 可换音色）

> **核心链路**：`输入音频` → `UVR 三步洗干（分人声 + 去混响 + 剥和声）` → `RMVPE 音高分析与防破音定调` → `风格预处理（自然柔和 / 实声去气声）` → `Applio RVC v2 推理（原生采样率 + soxr_vhq 44.1kHz 重采样）` → `纯唱歌干声 WAV` + `可选同步移调伴奏试听 MP3`。

---

## 0. 套件结构与插槽系统（Slots）

| 文件 | 作用 |
|---|---|
| `SKILL.md` | 本文件：Agent 操作协议、防翻车铁律与 Colab 驱动步骤 |
| [resources/voice_profiles.json](./resources/voice_profiles.json) | 音色插槽注册表（默认 `my_voice` + 柔和女声 / 中低女声 / 男声通用模板） |
| [resources/colab_rvc_singing_direct.ipynb](./resources/colab_rvc_singing_direct.ipynb) | 开箱即用 Google Colab GPU 一键直出笔记本（所有插槽集中在顶部 `CONFIG` 单元格） |
| [references/prompt-templates.md](./references/prompt-templates.md) | 可直接复制给任意 Agent 的定制化提示词（快速换歌版 / 多音色扩展版 / 返修微调版） |
| [references/pipeline-and-troubleshooting.md](./references/pipeline-and-troubleshooting.md) | 声学原理、两套预设的精确 FFmpeg/RVC 参数，以及听感返修对照表 |

### 核心插槽清单

| 插槽名 | 默认值 | 说明 / 扩展方式 |
|---|---|---|
| `{{VOICE_ID}}` | `my_voice` | 音色键名；在 `voice_profiles.json` 中新增条目即可管理多套个人/授权音色 |
| `{{MODEL_PTH}}` | `models/my_voice/model.pth` | RVC `.pth` 权重路径（Drive 相对路径或绝对路径） |
| `{{MODEL_INDEX}}` | `models/my_voice/model.index` | RVC `.index` 检索索引路径（没有可留空 `""`） |
| `{{TARGET_F0_HZ}}` | `290.0` | 目标音色舒适中位音高（Hz），用于 `PITCH_SHIFT="auto"` 自动定调（女声常用 `260–305`，男声常用 `145–175`） |
| `{{SONG_INPUT}}` | *（必填）* | 目标歌曲/导唱音频（`.mp3/.wav/.flac/.m4a`） |
| `{{CLIP_START}}` | `0` | 切片起始秒数（例如 `30`；整首填 `0`） |
| `{{CLIP_DURATION}}` | `0` | 切片时长秒数（例如 `60`；`0` 表示整首全曲） |
| `{{STYLE_PRESET}}` | `natural_gentle` | `natural_gentle`（自然柔和） / `solid_debreathed`（实声去气声） / `both`（两版都出） |
| `{{PITCH_SHIFT}}` | `auto` | `auto`（根据 RMVPE 实测中位音高自动算调）或手动整数半音（如 `0`、`+3`、`-2`） |
| `{{OUTPUT_MODE}}` | `both` | `dry_only`（仅纯干声 WAV） / `mix_only`（仅伴奏试听 MP3） / `both`（两者都出） |
| `{{COLAB_NOTEBOOK_URL}}` | *（可选插槽）* | 用户已有的 Colab 笔记本链接；留空则使用内置 `colab_rvc_singing_direct.ipynb` |
| `{{DRIVE_BASE_DIR}}` | `/content/drive/MyDrive/rvc_singing` | Google Drive 挂载后的统一工作根目录 |

---

## 1. 四条不可违反的防翻车铁律

1. **三步洗干导唱，严禁跳过“去和声”**：
   直接把只做了伴奏分离的人声塞进 RVC，副歌叠轨和声会让 `rmvpe` 音高提取器在两个音高间跳变，产出明显破音/双音。必须依次执行：
   `UVR-MDX-NET-Voc_FT.onnx`（分离伴奏）→ `UVR-DeEcho-DeReverb.pth`（去混响/回声）→ `5_HP-Karaoke-UVR.pth`（剥离副歌和声，只留单声道主唱）。
2. **严禁对跨性别导唱盲目套 `±12` 半音**：
   必须先用 `RMVPE` 测出干净主唱的 `median` 与 `p95` 音高（Hz）再定调：
   - 若导唱中位音高已落在目标音色舒适区（偏差 `<= 2.2` 半音，例如女声导唱 `~295 Hz` 转柔和女声）→ **保持原调 `0`**（零伴奏变调失真）。
   - 若导唱为高音区男声（中位 `230–265 Hz`）转女声 → **原调 `0` 或 `+2 ~ +3` 半音**（严禁盲目 `+12`，否则副歌高音飙破 `750 Hz` 直接变尖破音）。
   - 若音区差距较大 → 按 `round(12 * log2(TARGET_F0_HZ / median_f0))` 计算，同时强制保护高音上限 `p95 * 2^(shift/12) <= MAX_SAFE_P95_HZ`。
3. **两大底层工程坑必防**：
   - **Applio `resample_sr` 变速 Bug**：调用 `VoiceConverter.convert_audio` 时**必须传 `resample_sr=0`**（按模型原生采样率如 `40000 Hz` 写出），随后再用 `librosa.resample(..., res_type="soxr_vhq")` 重采样到 `44100 Hz`；直接传 `resample_sr=44100` 会把 40kHz 样本贴上 44.1kHz 文件头，导致音频快进 10.25%、彻底脱拍跑调。
   - **FAISS 非 ASCII 路径兼容**：在 Windows 或含中文路径环境下，必须包装 `faiss.read_index`（失败时改用 `open(path, "rb")` + `faiss.deserialize_index`），防止 `.index` 静默加载失败。
4. **说话底子模型的气声控制规则**：
   用纯说话素材训练的 RVC 模型在唱抒情弱句时容易显得气声过重：
   - 想要**自然柔和**（适合同性别干净抒情导唱）：`index_rate=0.45`，`protect=0.50`，`volume_envelope=0.85`；
   - 想要**实声去气声**（干声扎实、消除句间吸气与虚气声）：先对导唱做噪声门 + 轻压缩 + 压 3.4kHz 以上气声 + 提 450Hz/1.2kHz 实音核心，再以 `index_rate=0.20~0.25`、`protect=0.50`、`volume_envelope=0.90` 推理，输出轻压 5kHz 以上嘶声。

---

## 2. 执行协议：指导 Agent 用 Colab 直出（五步走）

### 第一步 · 解析用户意图并填满插槽
1. 读取 [resources/voice_profiles.json](./resources/voice_profiles.json) 加载对应 `VOICE_ID`（缺省为 `my_voice`）。
2. 从用户指令中抽取 `{{SONG_INPUT}}`、`{{CLIP_START}}` / `{{CLIP_DURATION}}`、`{{STYLE_PRESET}}`、`{{PITCH_SHIFT}}`、`{{OUTPUT_MODE}}`、`{{COLAB_NOTEBOOK_URL}}`。
3. 仅向用户确认缺失的必填槽（目标歌曲与待使用的模型路径），其余全部使用安全默认值，避免反复追问。

### 第二步 · 准备 Google Drive 工作区
在用户的 Google Drive（`{{DRIVE_BASE_DIR}}`）下保持统一目录结构：
```text
MyDrive/rvc_singing/
├── models/
│   └── {{VOICE_ID}}/              # 放对应角色的 .pth 与 .index
├── songs/                         # 放待转换歌曲/导唱
├── notebooks/
│   └── colab_rvc_singing_direct.ipynb
└── outputs/                       # 自动落盘：纯干声 WAV + 伴奏试听 MP3
```

### 第三步 · 在 Colab GPU 上运行直出（两条路径二选一）

#### 路径 A：使用本技能内置一键笔记本（推荐，100% 复现完整防踩坑链路）
1. 打开用户 Drive 里的 `colab_rvc_singing_direct.ipynb`（或通过 GitHub Open in Colab 链接直接打开）。
2. 若浏览器未登录 Google 账号，**暂停并请用户亲自完成登录**（严禁代填账号密码）。
3. 确认运行时为 **T4 GPU**（或 L4 / A100）。
4. 只修改 **Cell 2 的 `CONFIG` 字典** 填入本次插槽，点击 `全部运行 (Run all)`，约 2–4 分钟后全部成品自动写入 `MyDrive/rvc_singing/outputs/`。

#### 路径 B：驱动用户自己已有的 Colab 笔记本（`{{COLAB_NOTEBOOK_URL}}`）
1. 打开 `{{COLAB_NOTEBOOK_URL}}`，确认已切 GPU 并挂载 Drive。
2. 若原笔记本缺少 UVR 去混响/去和声环节，在推理前补跑本技能 Cell 4 的三步洗干与 F0 测算。
3. 将经过验证的参数准确写入用户笔记本表单：`f0_method="rmvpe"`、`embedder_model="contentvec"`、`resample_sr=0`（后接 `soxr_vhq` 转 44.1kHz）、`protect=0.5`、对应风格预设的 `index_rate` 与 `volume_envelope`，以及 RMVPE 实测后的安全 `pitch`。

### 第四步 · 机器质检与听感验收（交付硬门禁）
1. **时长对齐**：输出干声/混音时长与输入切片误差 `< 0.10 s`（排除变速 Bug）。
2. **电平健康**：`peak` 在 `0.35 ~ 0.96` 之间（无削波、无空轨），`rms > 0.03`。
3. **索引生效**：日志中无 FAISS 读取失败报错。
4. **听感抽检**：抽检主歌弱句与副歌高潮，确认无双音破音、无明显句间吸气声、人声与伴奏不跑调不脱拍。

### 第五步 · 交付与按反馈返修
向用户汇报输出文件路径/链接、实测导唱音高、最终变调与风格预设；若用户提出听感调整要求，按 [references/pipeline-and-troubleshooting.md](./references/pipeline-and-troubleshooting.md) 精准微调并复用已有干净导唱快速重跑。
