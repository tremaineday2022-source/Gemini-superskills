---
name: live-docs-code-accuracy
description: Prevents hallucinated APIs, outdated syntax, and broken refactors by grounding code changes in live Context7/DeepWiki documentation, LSP symbol inspection, and mandatory test/typecheck verification. Use whenever writing, upgrading, refactoring, or reviewing code using external libraries, frameworks, or multi-file codebases. Do not use for non-technical prose or creative writing.
---

# Live Docs & Code Accuracy

Ensures every line of generated or refactored code matches your actual dependency versions and passes local verification.

## When to Use

- Writing code against fast-changing libraries, SDKs, or cloud APIs
- Refactoring functions, types, or interfaces shared across multiple files
- Fixing compiler, type, deprecation, or runtime API mismatch errors

## Steps

1. **Check Installed Versions First:**
   Inspect the project manifest (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `.csproj`) to confirm exact major/minor versions in use before assuming syntax.
2. **Fetch Version-Accurate Documentation:**
   - Query `context7` (or `ms_learn`) for the exact library and version signature whenever using non-trivial APIs, configuration schemas, or recent framework features.
   - If official docs lack concrete integration examples, query `deepwiki` or `gh_grep` for real-world usage patterns.
3. **Inspect Callers & Types at the Symbol Level:**
   Before changing any function signature, class, or shared type, use `serena` find-references (or `rg -w "<symbol>"`) to locate every caller and test file affected.
4. **Apply Minimal, Atomic Edits:**
   Change only what is required for the task. Preserve existing project conventions, error handling patterns, and imports.
5. **Run Verification Before Reporting Completion:**
   Execute the fastest deterministic check covering your change (typechecker, linter, and targeted unit test). Fix any newly introduced warnings or errors immediately.

## Gotchas

- Never mix syntax across major framework versions (such as React Router v5 vs v7, Pydantic v1 vs v2, or Next.js Pages vs App Router) without checking the repo first.
- Never claim tests pass unless you actually executed the command in this turn and observed a zero exit code.
