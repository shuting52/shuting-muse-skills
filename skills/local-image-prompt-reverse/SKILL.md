# 图生提示词反推

## 先读图再拆解

- 用 `muse.read` 把用户给的图片读进上下文，逐层拆解，不凭印象编造。

- 先看主体与场景，再看风格与介质，打光与色彩，构图与镜头，以及细节与氛围。

## 交付两个版本提示词

- 先交付版本 A，也就是结构化 JSON，再附 negative_prompt 与 parameters。

- 再交付版本 B，也就是自然语言短提示词，控制在 200 词以内。

- 分析文字用用户的语言输出，JSON 键保留英文，JSON 值用用户语言。

## 标明来源，绝不把反推当原文

- 把每一条反推出的提示词都标为反推版，绝不把它说成作者的原文提示词。

- 写清你实际用过的来源，同时写清你没有看到的东西，例如原文提示词或者账号生成历史。

- 当用户要的是她自己的原文提示词时，先从她账号的已发布作品或者生成历史里取原文。

- 当账号访问被挡住时，直接说清拿不到原文，只把反推版当作推测提供。

- 当你要把提示词收进合集或者空间时，把原文和反推分成两组，原文放在前面。

- 当图片里有文字时，在分析里注明文字内容，不把文字放进提示词，同时说明反推提示词不能保证生成器复现出完全相同的字形。

## 交付前自查

- 只描述图里真实存在的内容，没有编造视觉细节。

- 图中文字，水印和界面元素只在分析里注明，不进提示词。

- 用户只说反推而不给图时，先请他发图，不反问其他。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- 当用户想要原文提示词时，先请他提供原文或者作品链接，只在拿不到原文时才用反推版。

- 当用户要求复刻验证时，先用反推提示词生成一张图，再把它和源图对照。
