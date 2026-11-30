---
name: rust-expert
description: Production-grade Rust engineering rules for coding agents. Prevents unwrap() leaks, unnecessary clones, and borrow-checker thrashing while enforcing idiomatic error handling and clippy verification.
license: MIT
---

# Rust Expert

Deterministic rules for writing safe, idiomatic, zero-bloat Rust code.

## 1. Error Handling

- **Never use `.unwrap()` or `.expect()` in production library or binary paths.** Reserve them strictly for `#[cfg(test)]` or compile-time-proven invariants (with a comment explaining why it cannot fail).
- Use `thiserror` for structured library error enums (`#[derive(Debug, thiserror::Error)]`).
- Use `anyhow::Result` and `.with_context(|| ...)` in CLI binaries and application entrypoints so callers get actionable error chains.
- Propagate errors with `?` instead of matching and re-wrapping manually.

## 2. Ownership and Borrowing

- **Accept borrowed slices in function signatures:** prefer `&str` over `&String`, `&[T]` over `&Vec<T>`, and `AsRef<Path>` over `&PathBuf`.
- **Stop fighting the borrow checker with `.clone()`:** before cloning, check if reordering borrows, passing a reference, or using `Cow<'_, str>` solves the lifetime issue.
- Return owned types from constructors (`String`, `Vec<T>`, `PathBuf`) unless the struct explicitly borrows from an input buffer.

## 3. Iterators and Zero-Cost Abstractions

- Prefer iterator chains (`.iter().filter(...).map(...)`) over index-based `for i in 0..vec.len()` loops.
- Use `is_empty()` instead of `len() == 0`.
- Avoid collecting intermediate `Vec`s when an iterator can be consumed directly.

## 4. Verification Loop

Before marking any Rust task complete, run all three checks in order:

```bash
cargo fmt -- --check
cargo clippy --all-targets -- -D warnings
cargo test
```

If any warning or test failure appears, fix the root cause rather than adding `#[allow(...)]` attributes.
