# 定制化 Agent 提示词模板（Colab RVC 唱歌干声直出）

以下提示词可直接复制给任意支持读取 Skill / 操作浏览器的 Agent（Antigravity、Claude Code、Cursor 等）。**日常换歌用模板 1；接入新音色模型用模板 2；听感微调用模板 3。**

---

## 模板 1：默认音色 · 换歌极速直出（日常最常用）

> 先在 Google Drive 的 `MyDrive/rvc_singing/models/my_voice/` 放好你自己的 `.pth` 和 `.index` 模型，之后每次换歌只需填 `{{...}}`：

```text
请先阅读并严格遵循技能 `colab-rvc-singing`（`SKILL.md` 及 `resources/voice_profiles.json`），使用我的 Google Colab GPU 为我直出唱歌音频。

【本次任务插槽】
- 音色配置：使用默认音色 `my_voice`（或改为我指定的 VOICE_ID：{{my_voice}}）
- 目标歌曲：{{填入歌名或路径，例如：/content/drive/MyDrive/rvc_singing/songs/demo_song.mp3}}
- 截取范围：{{填“全曲”，或起止秒数如“从 30 秒起截 60 秒”}}
- 唱腔风格：{{选填：自然柔和 / 实声去气声 / 两版都出}}（女声清亮抒情首选“自然柔和”，导唱气声重首选“实声去气声”）
- 变调方式：{{填“自动测音高定调”，或手动半音如“原调 0” / “+3” / “-2”}}
- 输出产物：{{选填：只要带伴奏试听 / 只要纯唱歌干声 / 纯干声和伴奏试听都要}}
- 我的 Colab 链接：{{粘贴你的 Colab 链接；如留空则打开技能内置的 colab_rvc_singing_direct.ipynb 运行}}

【必须执行的工艺铁律（不可省略）】
1. 导唱必须三步洗干：`UVR-MDX-NET-Voc_FT` 分离伴奏 → `UVR-DeEcho-DeReverb` 去混响 → `5_HP-Karaoke-UVR` 剥离副歌和声，严禁直接拿带和声的人声进 RVC。
2. 先用 RMVPE 实测导唱中位音高与 p95，再决定变调，严禁盲目 ±12 导致高音变尖破音或低音发闷。
3. Applio 推理时务必传 `resample_sr=0`（原生采样率写出）再用 `soxr_vhq` 重采样到 44.1kHz，严防 10% 变速脱拍；同时启用 FAISS 非 ASCII 路径安全读取。
4. 推理参数：`f0_method="rmvpe"`、`embedder_model="contentvec"`、`protect=0.5`；“自然柔和”用 `index_rate=0.45, volume_envelope=0.85`，“实声去气声”先做导唱去换气提实声预处理再用 `index_rate=0.25, volume_envelope=0.90`。
5. 若浏览器打开 Colab 需要登录 Google，请暂停让我手动点登录，不要跳过或卡死。
6. 生成后核对输出时长与原音频一致（误差 < 0.1s）、无削波，然后把 Google Drive 文件路径、实测音高和最终变调汇报给我。
```

---

## 模板 2：自定义多音色插槽版（切换任意其他 RVC 模型）

> 新增或切换任何本人/授权 RVC 音色（女声/男声/不同声线），填满下面插槽即可：

```text
请先阅读技能 `colab-rvc-singing`（`SKILL.md` 与 `resources/colab_rvc_singing_direct.ipynb`），按以下插槽配置在我的 Google Colab GPU 上直出唱歌干声与试听版。

【音色模型插槽】
- 音色标识 VOICE_ID：{{例如：my_female_v2 / friend_tenor}}
- 音色名称：{{例如：我的清亮女声 / 授权男声}}
- 模型权重 MODEL_PTH：{{例如：/content/drive/MyDrive/rvc_singing/models/my_female_v2/model.pth}}
- 检索索引 MODEL_INDEX：{{例如：/content/drive/MyDrive/rvc_singing/models/my_female_v2/model.index（没有就留空）}}
- 特征提取器 EMBEDDER：{{默认 contentvec；其他架构可填 spin / chinese-hubert-base}}
- 舒适中位音高 TARGET_F0_HZ：{{清亮女声 285-300 / 中低女声 245 / 流行男声 165}}
- 安全高音上限 MAX_SAFE_P95_HZ：{{清亮女声 550 / 中低女声 490 / 男声 360}}

【歌曲与风格插槽】
- 目标歌曲 SONG_PATH：{{歌曲路径}}
- 截取范围：起始 {{0}} 秒，时长 {{0（填0代表全曲）}} 秒
- 唱腔风格 STYLE_PRESET：{{natural_gentle / solid_debreathed / both}}
- 变调 PITCH_SHIFT：{{auto / 0 / +3 / -2}}
- 输出模式 OUTPUT_MODE：{{dry_only / mix_only / both}}

【运行环境与高级覆盖插槽】
- Colab 笔记本链接：{{粘贴我的 Colab URL，留空则使用技能内置一键笔记本}}
- Drive 工作根目录：{{/content/drive/MyDrive/rvc_singing}}
- 高级参数覆盖 CUSTOM_OVERRIDES（可选）：{{例如：{"index_rate": 0.35, "vocal_db": 1.5, "inst_db": -2.5}，不需要则留空 {} }}

【执行要求】
严格执行“三步 UVR 洗干（分人声 + 去混响 + 去和声）→ RMVPE 音高分析定调 → Applio RVC 推理（resample_sr=0 + soxr_vhq 44.1kHz）→ 时长与电平自检 → 写入 Drive outputs/ 并给出路径与参数摘要”。
```

---

## 模板 3：出完初版后的快速返修短指令

```text
基于刚刚在 Colab 跑出来的 {{曲目}}（{{音色名}}），不要重跑人声分离，直接复用已有干净主唱 `03_lead_clean.wav`，仅调整以下参数重跑推理与混音：
- 调整需求：{{例如：气声再少一点 / 音色再贴合模型一点 / 调再降 2 个半音 / 人声音量再大 1.5dB}}
- 覆盖参数 CUSTOM_OVERRIDES：{{例如：{"index_rate": 0.20, "volume_envelope": 0.92} 或 PITCH_SHIFT=-2}}
完成后保留原版本，新文件另存并对比汇报结果。
```
