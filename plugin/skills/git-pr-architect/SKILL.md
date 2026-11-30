---
name: git-pr-architect
description: Enforces atomic Conventional Commits, clean diffs, and structured PR descriptions for coding agents. Prevents giant mixed commits and vague commit messages.
license: MIT
---

# Git & PR Architect

Rules for keeping Git history clean, reviewable, and bisectable when working with AI coding agents.

## 1. Atomic Commit Discipline

- **One logical change per commit.** Do not bundle formatting, refactoring, dependency bumps, and feature logic into a single commit.
- Before staging, inspect `git status` and `git diff` to verify no scratch files, secrets, `.env`, or unrelated edits are included.
- Never run `git add -A` blindly when multiple unrelated files are dirty in the working tree; stage specific paths.

## 2. Conventional Commit Format

Use `<type>(<scope>): <imperative summary>` (lowercase, under 72 chars, no trailing period):

- `feat`: new user-facing capability
- `fix`: bug fix
- `refactor`: behavior-preserving code restructuring
- `perf`: measurable performance improvement
- `docs`: documentation or README changes
- `test`: adding or fixing tests
- `chore`: build, CI, or dependency updates

## 3. Pull Request Structure

Every PR description must answer three questions concisely:

1. **What changed and why:** 2 to 4 bullet points focused on intent, not file-by-file narration.
2. **Risk / Breaking changes:** Note migrations, config changes, or rollback steps if any.
3. **Verification:** Exact commands run (`cargo test`, `npm test`, `pytest`) and observed results.

## 4. Safety Guardrails

- Never force-push (`git push --force`) to `main` or `master`.
- Never amend or rewrite commits that are already pushed to a shared branch unless explicitly requested.
- Never skip hooks (`--no-verify`) to hide a failing lint or test check.
