---
name: conventional-commits
description: Write commit messages in Conventional Commits format and split work into small commits. Use when the user asks to commit, write a commit message, or clean up commits.
---

# Conventional Commits

## Format
```
<type>(<scope>): <summary in imperative mood, max 72 chars>

<body: why the change was needed, wrapped at 72 chars>
```
Types: feat, fix, docs, style, refactor, perf, test, build, ci, chore.

## Workflow
1. Run `git diff --staged`. If nothing is staged, look at `git status` and ask what to include.
2. If the diff mixes unrelated changes, propose splitting it, one commit per concern.
3. Scope = the feature or folder touched (`auth`, `ui`, `api`).
4. The body explains *why*, never repeats the diff.
5. Breaking changes: add `!` after the type and a `BREAKING CHANGE:` footer.

## Never
- Commit secrets, .env files or build output.
- Use vague summaries like "update stuff" or "fix bug".
