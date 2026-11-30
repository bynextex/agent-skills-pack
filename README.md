# Agent Skills Pack

[![Validate Skills](https://github.com/bynextex/agent-skills-pack/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/agent-skills-pack/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Production-ready `SKILL.md` rulesets for AI coding agents (Claude Code, Cursor, Antigravity, Codex). Built to eliminate common LLM coding pitfalls such as `.unwrap()` leaks in Rust, noisy token usage, messy Git commits, and breaking API changes.

AI kodlama ajanlari (Claude Code, Cursor, Antigravity, Codex) icin uretim kalitesinde `SKILL.md` kural paketleri. Rust kodlarinda `.unwrap()` sizintilari, gereksiz token tuketimi, karisik Git commitleri ve API sozlesme ihlalleri gibi yaygin LLM hatalarini engellemek icin gelistirilmistir.

## English Overview

### Included Skills

| Skill | Purpose |
| :--- | :--- |
| `rust-expert` | Enforces idiomatic Rust (`thiserror`/`anyhow`), zero-copy borrowing, and `fmt`/`clippy`/`test` verification loops. |
| `git-pr-architect` | Enforces atomic Conventional Commits, clean diffs, and structured PR descriptions. |
| `token-optimizer` | Reduces token burn by 50-70% via `rg` search-before-read, bounded line ranges, and filtered command output. |
| `api-guardian` | Enforces contract-first REST/OpenAPI/JSON validation, consistent error shapes, and backward compatibility. |

### Quick Install

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/install.ps1 | iex
```

**Project-local install:**
```bash
./install.sh ./.agents/skills
```

### Validation

```bash
python scripts/validate_skills.py
```

---

## Turkce Ozet

### Dahil Edilen Skiller

| Skill | Amac |
| :--- | :--- |
| `rust-expert` | Idiomatik Rust (`thiserror`/`anyhow`), sifir kopyali odunc alma ve `fmt`/`clippy`/`test` dogrulama dongusunu zorunlu kilar. |
| `git-pr-architect` | Atomik Conventional Commits, temiz diff ve yapilandirilmis PR aciklamalari uretir. |
| `token-optimizer` | Okumadan once `rg` ile arama, sinirli satir okuma ve filtrelenmis komut ciktilariyla token maliyetini %50-70 dusurur. |
| `api-guardian` | Kod uretiminden once REST/OpenAPI/JSON sozlesmelerini, hata formatlarini ve geriye donuk uyumlulugu dogrular. |

### Hizli Kurulum

**macOS / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/install.sh | bash
```

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/install.ps1 | iex
```

## License / Lisans

MIT License. See [LICENSE](LICENSE) for details.

Author: bynextex (https://github.com/bynextex) | X: https://x.com/kuntekul
