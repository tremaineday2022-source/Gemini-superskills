# Git Rescue, `gh` CLI & Hardened GitHub Actions Blueprints

## 1. Essential Git Rescue Commands

| Emergency | Safe Fix |
| :--- | :--- |
| Accidentally committed to `main` (not pushed) | `git branch feat/my-work && git reset --hard origin/main && git checkout feat/my-work` |
| Committed a secret / `.env` in last commit | `git rm --cached .env && echo ".env" >> .gitignore && git commit --amend --no-edit` (if pushed, **rotate the secret immediately!**) |
| Bad rebase or accidental `reset --hard` | `git reflog -n 15` → find good SHA → `git reset --hard <SHA>` |
| Find exact commit that introduced a bug | `git bisect start HEAD <good-tag> && git bisect run npm test` |
| Cleanly undo a pushed commit on `main` | `git revert <bad-SHA>` (safe, preserves history—never rewrite `main`) |

## 2. Everyday `gh` CLI Power Commands

```bash
# Create PR & watch CI finish live
gh pr create --title "feat(api): add rate limiting" --body "Closes #42"
gh pr checks --watch

# Inspect failed CI logs directly in terminal
gh run list --limit 5
gh run view <RUN_ID> --log-failed

# Cut a release with auto-generated changelog
git tag -a v1.4.0 -m "Release v1.4.0" && git push origin v1.4.0
gh release create v1.4.0 --generate-notes
```

## 3. Hardened CI Workflow Blueprint (`.github/workflows/ci.yml`)

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4 # Pin full commit SHA in high-security repos
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: pnpm
      - run: pnpm install --frozen-lockfile
      - run: pnpm lint
      - run: pnpm typecheck
      - run: pnpm test -- --ci
```
