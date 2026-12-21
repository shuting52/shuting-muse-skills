# SOURCE — local-liquid-glass

- 上游仓库：https://github.com/bilalgursen/liquid-glass
- 上游作者：Bilal Abdullah Gürşen
- 许可证：MIT（见 LICENSE，Copyright (c) 2026 Bilal Abdullah Gürşen）
- 克隆 HEAD：298441db16ffb529a30d9d735c5f0f3fa2c466e7
- 安装日期：2026-11-23
- 安装方式：只做 `git clone` 到 /tmp 再复制文件到本目录，未运行任何上游安装脚本、未执行远程代码；已排除 `.git`。
- 改动：SKILL.md 原文未改；仅改安装路径（上游默认 `npx skills add bilalgursen/liquid-glass`，此处按本地惯例装到 Muse 的 `~/workspace/custom-skills/`）。
- 内容：Liquid Glass UI 的 React 液态玻璃组件 Skill（WebGL2 玻璃着色器，12 个组件各一动词）。
  - `SKILL.md`
  - `references/components.md`（每个组件的 live demo 源码与 props 表）
  - `LICENSE`
- 关键边界（上游 SKILL.md 原文）：安装、绝不重写——用 shadcn 命令或原样复制 `src/components/liquid-glass/`，不自己写 shader、不移植、不简化；不改 `components/liquid-glass/` 内文件，只通过 props、`className` 与 `--glass-tint` 定制；要求 React 19、Tailwind CSS v4、`@/` 别名；部分组件需 `@ui-sdk/core`、`@ui-sdk/react`（beta，版本按安装时锁定），滑块/开关/复选框另需 `three`。
