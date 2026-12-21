# Cinematic Sci-Fi Director

原创电影级AI科幻短片制作Skill。

## 安装

将整个 cinematic-sci-fi-director 文件夹
导入支持Agent Skills规范的客户端。

具体ZIP层级和导入方式以目标平台要求为准。
如果平台要求SKILL.md处于ZIP根目录，
使用同时生成的 skill-root.zip。

## 使用示例

- 制作一部30秒电影级科幻短片。
- 启动《下一跳》项目。
- 制作《最后一盏灯》的完整分镜。
- 制作《退货》的角色设定。
- 启动PROJECT HUMANITY三部曲。
- 根据实际生成视频逐镜审片。
- 根据官方模型价格计算制作预算。

## 依赖

Python 3.9或更高版本。

FFmpeg和ffprobe用于本地后期处理。

图片模型及视频服务需要独立配置和授权。
本Skill不包含账户凭证，不会自动获得模型权限。

config/tools.json中的工具名称为指定需求，
不是模型服务已连接的证明。

## 预算脚本

示例：

python scripts/budget.py --image-price 1 --video-price 2

以上数值仅用于演示，必须替换为官方实际单价。

## 合成脚本

将审核通过的视频整理为：

A01.mp4
A02.mp4
...
A10.mp4

准备已混音的30秒音频 final.wav。

执行：

python scripts/render.py --input clips --project A --audio final.wav --output final.mp4

脚本执行基础剪辑合成。
字幕、创意转场、调色和复杂混音需要额外处理。

## 注意事项

本Skill提供制作规范、项目模板、
提示词及本地辅助脚本。

实际模型调用依赖运行平台的工具权限。
不能仅凭安装Skill获得第三方付费服务。

所有脚本应在本地检查后运行。
