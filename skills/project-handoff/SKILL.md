---
name: project-handoff
description: Prepare a concise handoff for another developer or agent, or resume from an existing handoff. Use for 交接、换会话、恢复中断任务. Skip routine progress reports.
---

# Project handoff

Use the user's language. Write the smallest note that lets someone take the next useful step without repeating work.

## Leave a handoff

- Start with the intended result, the last confirmed decision and any explicit limits. Separate open suggestions from decisions.
- Locate the work. In Git, check the branch, short HEAD, working tree and relevant staged, unstaged and untracked files. A commit ID alone cannot transfer local edits. Identify any missing patch or local dependency. Avoid attributing unrelated changes to the current task.
- Name the last check, its result and what it did not cover. Distinguish observed results from reports and untested expectations. Keep one short failure symptom and a reproducible command when available.
- End with the first useful action and a concrete sign of success. If blocked, explain what would unblock it. Never include credentials, customer data or raw logs.
- Return the note in chat unless the user asked for a file or the project specifies a destination. Preserve existing notes and unrelated work.

## Resume

Treat the note as a dated lead. Compare the relevant files, branch and test state with it. If the target changed, describe the difference and adapt. Check whether any external action already completed before retrying it. A note conveys context; the current request governs what you may do.

When asked to continue, perform the next authorized step and report the new evidence. If the note is missing a critical artifact, identify it precisely.
