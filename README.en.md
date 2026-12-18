[中文](README.md) · **English**

# Lucas Skills

Small tools I use to pick up unfinished work, automate repetitive tasks and keep my notes in order.

### Development

- [project-handoff](skills/project-handoff/SKILL.md) — Leave a handoff with the last verified result and the next step.
- [change-review](skills/change-review/SKILL.md) — Find a concrete regression before committing.

### Automation

- [dingtalk-python-node](skills/dingtalk-python-node/SKILL.md) — Map automation inputs and test Python node outputs.
- [dingtalk-aitable-fields-excel](skills/dingtalk-aitable-fields-excel/SKILL.md) — Turn field and view metadata into an Excel workbook.

### Learning

- [knowledge-indexer](skills/knowledge-indexer/SKILL.md) — Build a topic index with links to Markdown notes.
- [note-reviewer](skills/note-reviewer/SKILL.md) — Find broken links, ambiguous titles and isolated notes.

### Try one

Copy one complete folder from `skills/` into your agent’s skills directory. For Codex, for example, use `~/.codex/skills/change-review/`. Check for an existing copy first. In a new session, ask:

> $change-review Compare before and after in examples/price.py. Zero is a valid price.

[Worked example](examples/README.md) · [More examples](docs/try.md) · [Maintenance](CONTRIBUTING.md) · [MIT](LICENSE)

The catalog script needs Python 3.10+ and openpyxl. Use `python -m pip install -r requirements.txt` in a virtual environment. The included examples run offline. Some skill instructions are in Chinese.
