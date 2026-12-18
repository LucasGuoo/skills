[中文](README.md) · **English**

# Lucas’s toolbox

Two things I keep doing when I write software: picking up work in a fresh session and looking for regressions before a commit. These skills cover one task each.

| Task | Skill | Try asking |
| --- | --- | --- |
| Continue in another session | [project-handoff](skills/project-handoff/SKILL.md) | Leave a handoff that tells me which test still fails. |
| Check a change | [change-review](skills/change-review/SKILL.md) | Which existing use case could break? Show me how to reproduce it. |

## Try both

[One change, two tasks](examples/README.md) shows how a default value can turn a free item into a full-price purchase. The example runs with Python.

## Use a skill

Download this repository and copy the entire folder for the skill you want into your tool’s skills directory. For example, with Codex, copy `skills/project-handoff` to `~/.codex/skills/project-handoff`. Check for an existing folder before copying.

Start a new session with `$project-handoff` or `$change-review` followed by your request. Each folder contains instructions and UI metadata. There is no setup script. You can also read the instructions as a standalone prompt.

[MIT License](LICENSE)
