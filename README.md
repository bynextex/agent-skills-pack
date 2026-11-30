# Agent Skills Pack

[![Validate Skills](https://github.com/bynextex/agent-skills-pack/actions/workflows/ci.yml/badge.svg)](https://github.com/bynextex/agent-skills-pack/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

Production-ready `SKILL.md` rulesets for AI coding agents (Claude Desktop, Claude Code, Cursor, Antigravity, Codex). Built to eliminate common LLM coding pitfalls such as `.unwrap()` leaks in Rust, noisy token usage, messy Git commits, and breaking API changes.

AI kodlama ajanları (Claude Desktop, Claude Code, Cursor, Antigravity, Codex) için üretim kalitesinde `SKILL.md` kural paketleri. Rust kodlarında `.unwrap()` sızıntıları, gereksiz token tüketimi, karışık Git commitleri ve API sözleşme ihlalleri gibi yaygın LLM hatalarını engellemek için geliştirilmiştir.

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

## Türkçe Özet

### Dahil Edilen Skiller

| Skill | Amaç |
| :--- | :--- |
| `rust-expert` | İdiomatik Rust (`thiserror`/`anyhow`), sıfır kopyalı ödünç alma ve `fmt`/`clippy`/`test` doğrulama döngüsünü zorunlu kılar. |
| `git-pr-architect` | Atomik Conventional Commits, temiz diff ve yapılandırılmış PR açıklamaları üretir. |
| `token-optimizer` | Okumadan önce `rg` ile arama, sınırlı satır okuma ve filtrelenmiş komut çıktılarıyla token maliyetini %50-70 düşürür. |
| `api-guardian` | Kod üretiminden önce REST/OpenAPI/JSON sözleşmelerini, hata formatlarını ve geriye dönük uyumluluğu doğrular. |

### Kurulum

#### 1. Claude Desktop (Masaüstü Uygulaması)

**Eklentiler -> Ekle -> Pazar yeri ekle** penceresini açıp şu değeri yapıştırın:

```text
bynextex/agent-skills-pack
```

*(Tam URL gerekirse `https://github.com/bynextex/agent-skills-pack.git` adresini kullanın.)*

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
