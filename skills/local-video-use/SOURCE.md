# 来源与同步说明

- 上游仓库：https://github.com/browser-use/video-use
- 安装内容：整库文件拷贝（SKILL.md、helpers/、skills/manim-video/、tests/、README.md、install.md、pyproject.toml、LICENSE 等，共 36 个文件，约 844K），未拷贝 .git。
- 安装日期：2026-12-15
- 上游 HEAD（安装时）：43cfc566833548093455c9d4a46bd69913b7e552（2026-10-08，README: point cloud link to video-use.com waitlist (#222)）
- 本地路径：`~/workspace/custom-skills/local-video-use/`
- 安装方式：用户 2026-12-15 明确同意后，只克隆、只复制文件；未运行上游 install.md，未运行 pip/uv 安装，未配置任何 Key。
- 后续上游更新时，需重新克隆核对 HEAD 后再同步，不能只凭旧文件断言已是最新。

## 运行时现状（2026-12-15 核查）

- 本机已有：ffmpeg/ffprobe 8.1.2、Python 3.12.3。
- librosa 已装（2026-12-15 用户点头）：装在技能自带虚拟环境 `.venv/`（约 600M，含 scipy/scikit-learn/numba 等传递依赖），librosa 1.0.1；因新版 numpy 2.5.5 与系统旧 matplotlib 冲突，matplotlib 3.11.2、Pillow 13.0.0、requests 2.34.2 一并装进 .venv。**跑 helpers 必须用 `.venv/bin/python helpers/xxx.py`，不要用系统 python3。** 已验：librosa/requests/matplotlib/Pillow/numpy 全部可导入，helpers/*.py py_compile 通过。未真跑转录/渲染。
- 仍缺：manim（可选 animations 依赖），要用 Manim 动画槽时再装。
- 免费本地转录已接好（2026-12-15 用户让找 ElevenLabs 替代）：sherpa-onnx 2.0.4（Apache-2.0）+ SenseVoiceSmall int8 模型（2025-09-09 版，models/ 共 234M，含 Silero VAD 0.6M；模型源自 FunASR SenseVoice，权重授权以模型卡为准，商用打包分发前需再核），适配脚本 `helpers/transcribe_local.py` 输出与 Scribe 相同 JSON，SKILL.md 已改为默认走本地、不再要 ElevenLabs Key。实测（本机 2 线程）：律师台词 5.6s 音频 3.8s 转完一字不差；甘雨语音 11.7s 用 8.7s，仅人名同音字错（淑婷→舒婷、甘雨→干雨）；pack_transcripts.py 打包正常。RTF 约 0.7，13 分钟素材约转 9 分钟。局限：只支持中/粤/英/日/韩、无说话人分离（全标 speaker_0）、填充词不保证逐字保留。ElevenLabs 路径保留未删，用户明确给 Key 并要求时才用。
- 触发说法：video-use、用 video-use 剪视频、对话剪辑、聊天剪片。
- 中文字幕分组已修（2026-12-15 晚实测）：上游按英文 2 词一条分组，本地引擎中文是逐字 token，原样会出「早 上」这种 2 字带空格闪烁字幕。`helpers/render.py` 已加 CJK 分组（约 12 字一条、中文标点/停顿断句、无空格拼接、尾巴 1-3 字并入上一条），英文分组不变；新增 `tests/test_render_captions_cjk.py`，全套 29 个测试过。端到端冒烟：竖屏合成片→本地转录→render 出 1080x1920 成片，抽帧确认中文整句字幕正常显示（Noto Sans CJK 回退，无豆腐块）。
