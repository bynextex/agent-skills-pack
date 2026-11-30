---
name: token-optimizer
description: Reduces coding agent token consumption by 50-70% through targeted searches, bounded file reads, and filtered command output. Use on large repositories or long debugging sessions.
license: MIT
---

# Token Optimizer

Practical rules to keep agent context windows lean, fast, and focused on signal over noise.

## 1. Search Before Reading

- **Never read an entire file just to locate a symbol.** Search first with `rg -n "<pattern>"` or `grep -rn` to get exact file paths and line numbers.
- Read only the relevant line range (typically 40 to 150 lines) around the target function or struct.
- Do not re-read lines already inspected in the current session unless the file was modified.

## 2. Filter Verbose Command Output

- Pipe noisy build, install, or test logs through tail/grep/head filters when only failures matter:
  - Rust: `cargo test --quiet` or `cargo test 2>&1 | tail -n 40`
  - Node: `npm test -- --silent` or `npx vitest run --reporter=dot`
  - Python: `pytest -q --tb=short`
  - Git: `git diff --stat` before `git diff`
- Never dump minified bundles, lockfiles (`package-lock.json`, `Cargo.lock`), or `node_modules` into context.

## 3. Batch Independent Operations

- Group independent file reads and read-only checks into parallel calls rather than sequential turns.
- Keep tool summaries and intermediate explanations concise; save detailed walkthroughs for the final answer.

## 4. Compress Large Outputs

When available, use a CLI compressor such as `cargo-agent-tools compress` on large logs or JSON payloads before passing them into model context.
