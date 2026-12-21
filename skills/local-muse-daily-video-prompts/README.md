# Muse 每日不重复视频提示词包（跳舞 / Vlog）

视频由 Muse 生成，这个包只负责每天给 Muse 一条不重复、可直接使用的中文提示词。写法参考 @beizhi606 的 muse 提示词结构。

## 文件说明
| 文件 | 用途 |
|---|---|
| SYSTEM_PROMPT.md | 整段粘贴到 Muse 的自定义指令/项目指令，Muse 就会自己选题、防重复、写提示词 |
| themes.json | 选题池：类别、舞种、Vlog 主题、场景、服装、机位、光线、情绪 |
| history.jsonl | 用过的题材记录，每天追加一行，用来防重复 |
| PROMPT_TEMPLATE.md | 空白提示词模板 |
| today-example.md | 完整示例：海边栈桥·日落散步 Vlog |
| daily_runner.py | 可选：不用 AI，本地按日期选出今天不重复的设定 |
| SKILL_reference.md | 原始 Skill 说明，供参考 |

## 首日快速开始
1. 打开 Muse，把 SYSTEM_PROMPT.md 的全部内容粘贴进自定义指令或项目指令。
2. 上传你的参考图：@Image1 是脸部大头照，@Image2 是服装三视图或全身照（可以不传，Muse 会用备用穿搭）。同时附上 themes.json 和 history.jsonl。
3. 对 Muse 说：「出今日视频」。Muse 会先输出提示词和一行新增历史，再生成视频。
4. 把那行新增历史复制到 history.jsonl 末尾保存，第二天再附上这个文件，就不会重复。

## 可选：本地选题
```
python3 daily_runner.py           # 今天的设定
python3 daily_runner.py --save    # 同时写入 history.jsonl
```
把输出贴给 Muse，让它按 SYSTEM_PROMPT 扩写成完整提示词。

## 小贴士
- Muse 审核较严，生成失败时可以简化服装描述、换个动作重试，或者拆成几段生成。
- 想一次出几条，就说「出 3 条」，这几条之间也会互不重复。
