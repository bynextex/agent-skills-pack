# Agent Skills Pack

[![Validate Skills](https://github.com/bynextex/agent-skills-pack/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/agent-skills-pack/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Production-ready `SKILL.md` rulesets for AI coding agents (Claude Desktop, Claude Code, Cursor, Antigravity, Codex). Built to eliminate common LLM coding pitfalls such as `.unwrap()` leaks in Rust, noisy token usage, messy Git commits, and breaking API changes.

AI kodlama ajanlari (Claude Desktop, Claude Code, Cursor, Antigravity, Codex) icin uretim kalitesinde `SKILL.md` kural paketleri. Rust kodlarinda `.unwrap()` sizintilari, gereksiz token tuketimi, karisik Git commitleri ve API sozlesme ihlalleri gibi yaygin LLM hatalarini engellemek icin gelistirilmistir.

## English Overview

### Included Skills

| Skill | Purpose |
| :--- | :--- |
| `rust-expert` | Enforces idiomatic Rust (`thiserror`/`anyhow`), zero-copy borrowing, and `fmt`/`clippy`/`test` verification loops. |
| `git-pr-architect` | Enforces atomic Conventional Commits, clean diffs, and structured PR descriptions. |
| `token-optimizer` | Reduces token burn by 50-70% via `rg` search-before-read, bounded line ranges, and filtered command output. |
| `api-guardian` | Enforces contract-first REST/OpenAPI/JSON validation, consistent error shapes, and backward compatibility. |

### Install

Choose your tool below. Each command works standalone.

#### 1. Claude Desktop (Plugins UI)

Open **Plugins -> Add -> Add Marketplace** and enter:

```text
bynextex/agent-skills-pack
```

*(If your client requires a full URL, use `https://github.com/bynextex/agent-skills-pack.git`)*

Then install **agent-skills-pack** from the marketplace list.

> **Submitting to Anthropic Plugin Directory:** Set **Repository** to `https://github.com/bynextex/agent-skills-pack` and **Plugin path** to `plugin`.

#### 2. Claude Code

**Option A: Plugin Marketplace (recommended)**

Run inside Claude Code:
```text
/plugin marketplace add bynextex/agent-skills-pack
```

Then install the plugin:
```text
/plugin install agent-skills-pack@agent-skills-pack
```

**Option B: Project `CLAUDE.md`**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/CLAUDE.md -o CLAUDE.md
```

#### 3. Cursor

Add as a project rule (`.cursor/rules/agent-skills-pack.mdc`):
```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/.cursor/rules/agent-skills-pack.mdc -o .cursor/rules/agent-skills-pack.mdc
```

#### 4. Antigravity

**macOS / Linux:**
```bash
git clone --depth 1 https://github.com/bynextex/agent-skills-pack.git /tmp/asp-pack && bash /tmp/asp-pack/install.sh && rm -rf /tmp/asp-pack
```

**Windows (PowerShell):**
```powershell
git clone --depth 1 https://github.com/bynextex/agent-skills-pack.git "$env:TEMP\asp-pack"; & "$env:TEMP\asp-pack\install.ps1"; Remove-Item -Recurse -Force "$env:TEMP\asp-pack"
```

#### 5. Codex (OpenAI Codex CLI)

**Global skills (`~/.codex/skills`):**
```bash
git clone --depth 1 https://github.com/bynextex/agent-skills-pack.git /tmp/asp-pack && bash /tmp/asp-pack/install.sh "$HOME/.codex/skills" && rm -rf /tmp/asp-pack
```

**Per-project `AGENTS.md`:**
```bash
curl -fsSL https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/AGENTS.md -o AGENTS.md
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

### Kurulum

#### 1. Claude Desktop (Masaustu Uygulamasi)

**Eklentiler -> Ekle -> Pazar yeri ekle** penceresini acip su degeri yapistirin:

```text
bynextex/agent-skills-pack
```

*(Tam URL gerekirse `https://github.com/bynextex/agent-skills-pack.git` adresini kullanin.)*

> **Anthropic Plugin Directory gonderimi icin:** **Depo** alanina `https://github.com/bynextex/agent-skills-pack`, **Plugin path** alanina `plugin` yazin.

#### 2. Claude Code

```text
/plugin marketplace add bynextex/agent-skills-pack
/plugin install agent-skills-pack@agent-skills-pack
```

#### 3. Cursor

```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/bynextex/agent-skills-pack/main/.cursor/rules/agent-skills-pack.mdc -o .cursor/rules/agent-skills-pack.mdc
```

#### 4. Antigravity

**macOS / Linux:**
```bash
git clone --depth 1 https://github.com/bynextex/agent-skills-pack.git /tmp/asp-pack && bash /tmp/asp-pack/install.sh && rm -rf /tmp/asp-pack
```

**Windows (PowerShell):**
```powershell
git clone --depth 1 https://github.com/bynextex/agent-skills-pack.git "$env:TEMP\asp-pack"; & "$env:TEMP\asp-pack\install.ps1"; Remove-Item -Recurse -Force "$env:TEMP\asp-pack"
```

#### 5. Codex (OpenAI Codex CLI)

```bash
git clone --depth 1 https://github.com/bynextex/agent-skills-pack.git /tmp/asp-pack && bash /tmp/asp-pack/install.sh "$HOME/.codex/skills" && rm -rf /tmp/asp-pack
```

## License / Lisans

MIT License. See [LICENSE](LICENSE) for details.

Author: bynextex (https://github.com/bynextex) | X: https://x.com/kuntekul
