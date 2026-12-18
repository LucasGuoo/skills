**中文** · [English](README.en.md)

# Lucas 的工具箱

写代码时，有两件事我经常要做。换一个会话，交代清楚手上的工作。准备提交，看看自己有没有漏掉什么。

我把这两件事分别写成了一个 Skill。可以单独用，也可以拿同一份改动试试它们各自会做什么。

| 想做什么 | 选哪个 | 可以这样说 |
| --- | --- | --- |
| 让下个会话接着做 | [project-handoff](skills/project-handoff/SKILL.md) | 帮我交接当前改动，写清楚还有哪个测试没过。 |
| 提交前找回归 | [change-review](skills/change-review/SKILL.md) | 看看这次改动会影响哪些旧用法，给我一个能复现的例子。 |

## 试一试

[同一个改动，两种用法](examples/README.md) · 一个默认值让「免费」变成了「原价」。用 Python 就能复现。

## 使用

下载本仓库，将需要的整个子目录复制到你的工具读取 Skills 的位置。例如使用 Codex 时，可以把 `skills/project-handoff` 放到 `~/.codex/skills/project-handoff`。若已存在同名目录，先比较内容，避免覆盖自己的版本。

在新会话里输入 `$project-handoff` 或 `$change-review`，再写你的要求。两个 Skill 都只包含说明和界面配置，无需安装脚本。它们也可以直接作为提示词阅读。

[MIT 许可证](LICENSE)
