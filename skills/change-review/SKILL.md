---
name: change-review
description: Review a specific patch, commit or working tree for actionable regressions before merge. Use for 代码审查、提交前检查、回归检查. Skip general architecture discussions and standalone style rewrites.
---

# Change review

Use the user's language. Default to a read-only review. Respect the requested scope and repository instructions.

## Establish what changed

Identify the requested base and target. For local work, inspect both staged and unstaged changes and relevant new files. For a branch, compare from its merge base with the intended target. If a base is unavailable, say which comparison you could make.

Read the affected callers, tests and documented contract. Trace a concrete input through the old and new paths. Pay attention to valid falsy values, missing input, error propagation, repeated calls and compatibility with persisted data where relevant.

## Test the claim

Prefer the smallest safe reproduction. Inspect test setup before running it. Use isolated fixtures when a check could contact a service or alter user data. Never claim an unrun test passed. Check whether a suspected issue predates the change or is intentional.

## Report

Lead with findings ordered by impact. For each, cite the changed file and line or symbol, trigger, expected and actual behavior, consequence and a targeted regression test. Mark inference and give a way to resolve uncertainty. Keep style suggestions separate and omit speculative failures.

If no actionable issue is found, say so and identify the main untested path. State the comparison and checks performed. Do not modify files, post comments or approve a change unless requested.
