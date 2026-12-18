# Stack Playbook: Rust (Axum / Tokio)

## Recommended Folder Structure
```text
src/
├── main.rs              # Tokio runtime + router + /health
├── config.rs            # Typed env config
├── routes/              # Axum handlers & extractors
├── services/            # Domain logic
├── db/                  # SQLx queries & pool
└── error.rs             # IntoResponse unified error enum
migrations/              # sqlx migrate SQL files
tests/                   # Integration tests
```

## Lint, Format, Typecheck & Test Tools
- **Format & Lint:** `cargo fmt --check` + `cargo clippy --all-targets -- -D warnings`
- **Test & Coverage:** `cargo test` (`cargo tarpaulin` or `cargo llvm-cov` for coverage)
- **Audit:** `cargo audit`

## CI Snippet
```yaml
- uses: dtolnay/rust-toolchain@stable
  with: { components: "rustfmt, clippy" }
- run: cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
```

## Common Pitfalls
- Using `.unwrap()` or `.expect()` in request paths instead of `?` with `Result`.
- Blocking the Tokio async runtime with synchronous I/O or CPU-heavy loops.
- Skipping `sqlx::migrate!` or compile-time query checks.
