

# 搞笑对话短视频

## Purpose
把一个选题变成一条可直接发布的 AI 搞笑对话视频。覆盖剧本、画面、配音、合成、发布五段，全部本地可跑、可批量复制。

## Workflow
1. **立梗**：一句话定"核心误会"（把专业人士当成另一个职业）。没有好梗就去 `references/script-formula.md` §1 选题库挑。
2. **写剧本**：按"开场误会 → 离谱事升级（2-3件）→ 文字游戏 → 点题收尾"写 12-18 句对白，逐句标说话人。数字全用中文口语（"三十"不写"30"），不掺舞台提示。公式与示例见 `references/script-formula.md`。
3. **定角色出图**：律师（西装、书架、无语脸）+ 咨询者（特征鲜明、表情夸张）+ 1 张空镜。提示词模板见 `references/production.md` §1；多集沿用同一套人物描述保一致。
4. **配音**：逐句合成 `tts speak --language zh`，律师用沉稳声 `avocado_v2:vd2_exacting_pillar`，咨询者用欢快声 `avocado_v2:vd2_r82_rep5k_0686_v068_28k_g5k`。逐句出 mp3 并用 ffprobe 记录时长，供合成卡点。
5. **合成**：按说话人轮切画面（轻微推进动效）、底部大字幕、顶部 AI 声明水印、2.8s 标题卡。ffmpeg 配方见 `references/production.md` §3（含三个必踩坑：crop 变量 `n`、drawtext 无 `fontindex`、**禁止 `-c copy` 拼 AAC**）。
   - 要真人动态而非静态图时，切 Seedance 2.5 路线见 `references/seedance.md`（多镜头+口型同步，字幕水印仍走本管线）。
6. **发布**：标题/标签/合集规范见 `references/publish.md`。

## Output Contract
- 交付：成片 MP4（1280×720，60-120秒）+ 剧本 TSV（speaker / voice / text 三列）+ 说明本集用的哪条梗。
- 自检清单：
  - [ ] 对白 ≥12 句，有"升级"结构（离谱程度递增）
  - [ ] 每句字幕 ≤3 行，配音与字幕逐字一致
  - [ ] 顶部"AI制作·纯属虚构·仅供娱乐"水印全程在
  - [ ] 标题卡带"AI生成"声明

## Operating Rules
1. 剧本必须原创，不得复述任何已发布作品的台词；可以致敬"把律师当法师"这类通用误会结构。
2. 用户只说"来一集"时，直接从选题库挑梗开干，不反问；只有换题材、换人设这种真分叉才问。
3. 批量做多集时，人物描述、声音 ID、字幕样式三件套保持不变，只换剧本。
4. 不确定的平台规则先查 `references/publish.md`，查不到就明说不确定，不编。
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
