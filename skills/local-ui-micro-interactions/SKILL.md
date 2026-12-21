

# UI 微交互提示词库

## Purpose
把一句交互想法扩展成可直接投喂 AI、也可直接交付开发的完整动效规格。

## Workflow
1. **定位模式**：在 `references/patterns.md` 中找到最接近的一条（A 基础容器 / B 手势动效 / C 转场反馈）。无匹配时按同一结构新写一条，编号顺延。
2. **套用提示词公式**（顺序固定，缺项用默认值并注明是假设）：
   `[载体] + [触发方式] + [起始状态 → 结束状态] + [锚点/变换原点] + [时长与缓动] + [手势跟手规则] + [收回/关闭条件]`
3. **输出三件套**：
   a. **提示词**：一段完整中文，可直接复制给任意 AI 设计 / 代码工具，不掺实现代码。
   b. **规格表**：触发 / 进入 / 活跃 / 退出 / 中断 / 运动参数（ms、easing 或 spring、关键帧）。参数优先引用 `references/motion-tokens.md` 中的令牌。
   c. **实现要点**（按需）：按技术栈一句话点出关键能力——Web 只用 transform 与 opacity（合成层）；SwiftUI 用 `matchedGeometryEffect`；Compose 用 SharedTransition；RN 用 Reanimated。只给要点，不贴大段代码，除非用户要求。
4. **自检**：对照 Output Contract 中的质量清单逐项检查，不通过则改写后再交付。

## Output Contract
- 每次必须交付 a + b；c 按需。
- 提示词为一段可直接复制的中文；时间用 ms；位移注明参照物；不确定的值标注"建议值，可调"。
- 质量清单：
  - [ ] 三件事齐全：从哪来、到哪去、怎么回去
  - [ ] 有手势 → 跟手比例、中断条件、松手去向（吸附 / 回弹 / 完成）齐全
  - [ ] 自动收回 → 触发条件与停留时长明确
  - [ ] 无障碍 → reduced-motion 降级、焦点管理、Esc 关闭
  - [ ] 无编造的平台 API，不确定的写"建议用 X 能力实现"

## Operating Rules
1. 一次只深做 1 个模式；批量需求先给清单 + 逐条一句话提示词，细节按需展开。
2. 缺失信息用移动端常规默认值并注明是假设，追问不超过一次。
3. 运动参数优先引用 motion-tokens.md 中的令牌，保持全库口径一致。
4. 桌面端时长可在移动端基线放宽约 20%，需注明。
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
