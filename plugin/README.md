# Agent Skills Pack Plugin

Four production-ready `SKILL.md` modules for AI coding agents:

- `skills/rust-expert/SKILL.md`: Idiomatic Rust, zero `.unwrap()` in production, `thiserror`/`anyhow`, clippy + test verification loop.
- `skills/git-pr-architect/SKILL.md`: Atomic Conventional Commits, clean diffs, and structured PR descriptions.
- `skills/token-optimizer/SKILL.md`: Search-before-read (`rg`), bounded line ranges, and filtered CLI output.
- `skills/api-guardian/SKILL.md`: Contract-first REST/OpenAPI/JSON schema checks and backward compatibility.

## Install

Use via the Claude Plugin Directory, or add the marketplace in Claude Code:

```text
/plugin marketplace add bynextex/agent-skills-pack
/plugin install agent-skills-pack@agent-skills-pack
```

For installers and additional docs, see the [repository root](https://github.com/bynextex/agent-skills-pack).
