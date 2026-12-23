**中文** · [English](README.en.md)

# Lucas Skills

写代码、整理表格、做笔记时，有些事情总要反复交代。我把这些做法写成了可以单独使用的 Skills。

### 开发

- [project-handoff](skills/project-handoff/SKILL.md) — 换个会话继续工作，留下验证结果和下一步。
- [change-review](skills/change-review/SKILL.md) — 提交之前，用一个具体例子检查改动会不会影响旧用法。

### 自动化

- [dingtalk-python-node](skills/dingtalk-python-node/SKILL.md) — 把钉钉自动化流的输入映射成下游需要的格式。
- [dingtalk-aitable-fields-excel](skills/dingtalk-aitable-fields-excel/SKILL.md) — 把字段、公式、关联和视图整理成 Excel。

### 学习与知识管理

- [knowledge-indexer](skills/knowledge-indexer/SKILL.md) — 按主题给 Markdown 笔记建一份可以点开的索引。
- [note-reviewer](skills/note-reviewer/SKILL.md) — 找出笔记里的断链、同名歧义和孤立页面。

### 先试一个

把 `skills/` 下需要的整个子目录复制到工具读取 Skills 的位置。以 Codex 为例，复制后应有 `~/.codex/skills/change-review/SKILL.md`。已有同名版本时先比较内容。用新会话打开本仓库，试着问：

> $change-review 比较 examples/price.py 里的 before 和 after。指定价为 0 代表免费，哪种写法会算错？

[价格审查与交接](examples/README.md) · [六个技能的示例和预期结果](docs/try.md) · [维护说明](CONTRIBUTING.md) · [MIT](LICENSE)

用 Python 3.10+ 在虚拟环境中运行 `python -m pip install -r requirements.txt`，再用 `python -m unittest discover -s tests -v` 离线检查脚本、样例输入和技能入口。也可以查看 [GitHub Actions 运行记录](https://github.com/LucasGuoo/skills/actions/workflows/examples.yml)。
