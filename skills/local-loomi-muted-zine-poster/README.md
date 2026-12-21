# Muted Zine Poster v0.1

一个用于生成低饱和度诗意纸感海报的 Agent Skill。适合日式/韩式独立杂志风格的极简海报，特点是：大面积留白、旧纸质感、破碎拼贴、档案式微文本、 muted grayscale 配色，无高饱和度色块。

## 效果示例

- 破碎陶罐与蕨类：碎片漂浮，裂缝中生长出植物
- 云雀与眼睛：翅膀里拼贴一只人类的眼睛
- 鱼与时钟：鱼眼被时钟取代，身体由报纸碎片拼成

## 安装

把 `muted-zine-poster-v01` 文件夹放到以下任意一个目录：

```bash
# Kimi Code 用户级 skill 目录
~/.kimi-code/skills/muted-zine-poster-v01/

# 通用 agent skill 目录（Claude Code、Codex 等也能识别）
~/.agents/skills/muted-zine-poster-v01/
```

## 使用

### 方式一：显式调用

```
/skill:gc-muted-zine-poster-v0-1
```

### 方式二：自然语言触发

直接说：

- "用 muted zine poster 做一张关于雨天的图"
- "生成一张低饱和度 zine poster，主题是旧书和咖啡"
- "帮我做一张破碎拼贴风格的海报，主题是时间和鱼"

## 和原版 Minimal Zine Poster 的区别

| | Minimal Zine Poster v0.1 | Muted Zine Poster v0.1 |
|---|---|---|
| 色彩 | 要求高饱和度视觉锚点（钴蓝、番茄红等） | 禁止高饱和色块，仅 muted grayscale 或极淡 wash |
| 氛围 | 更鲜明、有视觉焦点 | 更克制、安静、呼吸感更强 |
| 适用 | 需要一点色彩冲击的 zine 海报 | 纯低饱和、档案感、日记感海报 |

## Prompt 结构

SKILL.md 使用四段式 prompt 结构：

1. 画布 + 纸张 + 留白比例 + 视觉簇位置
2. 主体隐喻 + 锚点类型 + 锚点处理
3. 文字系统 + muted 色彩策略 + 印刷缺陷
4. 平面扫描氛围 + 规避列表

## 作者

由 [@moonlin1213](https://github.com/moonlin1213) 基于 [LiamGvchi/gc-minimal-zine-poster](https://github.com/LiamGvchi/gc-minimal-zine-poster) 的 `gc-minimal-zine-poster-v0-1` 改版，去掉了高饱和度色块要求，增加了 muted color engine 和破碎拼贴变体。

## License

[MIT](./LICENSE)。衍生版本保留了上游项目的版权声明。
