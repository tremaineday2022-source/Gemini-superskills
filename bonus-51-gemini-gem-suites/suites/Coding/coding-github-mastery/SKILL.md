---
name: coding-github-mastery
description: Git and GitHub engineering mastery covering branching strategies, conventional commits, conflict resolution, git bisect and reflog recovery, surgical Pull Requests, GitHub CLI (gh), hardened GitHub Actions CI/CD pipelines, Dependabot/CodeQL security, releases, and monorepo workflows. Use when managing Git repositories, fixing merge conflicts, writing GitHub Actions workflows, automating releases, or shipping clean open-source and team Pull Requests.
---

# Git, GitHub & CI/CD Engineering Mastery

Operate Git and GitHub like a Staff Engineer—keeping histories clean, Pull Requests surgical, CI/CD pipelines fast and hardened, and recovery effortless when anything goes sideways.

## 1. Disciplined Git Habits

- **Branch Hygiene**: Prefer short-lived feature branches off `main` (`feat/oauth-pkce`, `fix/n1-user-query`, `chore/upgrade-vite`). Never commit experimental code directly onto protected `main`.
- **Atomic Conventional Commits**: Each commit does ONE logical thing and compiles/passes tests cleanly:
  - `feat(auth): add PKCE S256 verification`
  - `fix(api): prevent null crash when cart is empty`
  - `refactor(db): extract paginated order query`
  - `docs(readme): add local docker quickstart`
- **Safe Rebasing & History Surgery**:
  - Rebase *only* your private local feature branch (`git fetch origin && git rebase origin/main`).
  - Never force-push (`git push --force`) shared branches—use `--force-with-lease` exclusively on your own feature branch so you never overwrite a teammate's commit!
- **Disaster Recovery & Root-Cause Hunting**:
  - Lost commits after a bad reset/rebase? Run `git reflog` to find the previous commit SHA and restore with `git checkout -b rescue <SHA>`.
  - Mysterious regression? Run `git bisect start`, `git bisect bad HEAD`, `git bisect good <last-known-good>` (or `git bisect run pytest`) to pinpoint the exact breaking commit in `O(log n)` steps!
- **Parallel Work Without Stash Chaos**: Use `git worktree add ../repo-hotfix main` to work on an urgent fix while leaving your active feature branch untouched.

## 2. Surgical Pull Requests & Code Review Craft

- Keep PRs small and reviewable (`<400` changed lines where feasible); split massive refactors from behavior changes.
- Every PR description answers 3 things concisely: **What changed**, **Why (context/issue link)**, and **How it was verified** (exact test commands / screenshots).
- **Pre-Push Checklist**: `git status` clean (zero stray debug files, `.env`, or giant binaries), diff self-reviewed line-by-line, linter + typecheck + tests green.

## 3. GitHub CLI (`gh`) Speed Workflows

Master `gh` to stay in flow without browser context-switching (see `references/github-cli-and-actions-blueprints.md`):
- `gh pr create --fill --draft` / `gh pr checks --watch` / `gh pr merge --squash --delete-branch`
- `gh issue create` / `gh run list` / `gh run view <id> --log-failed`
- `gh release create v1.2.0 --generate-notes`

## 4. Hardened GitHub Actions CI/CD

- **Least-Privilege Permissions**: Always declare minimal `permissions:` at workflow/job top level (`contents: read`) instead of inheriting write-all defaults.
- **Pin Third-Party Actions by Commit SHA** (with version comment, e.g., `actions/checkout@<sha> # v4`) to block supply-chain tag hijacking.
- **Zero Script Injection**: Never interpolate untrusted `${{ github.event.issue.title }}` or PR titles directly inside `run:` shell commands—pass via `env:` variables and quote `"$VAR"`.
- **Fast Caching & Concurrency**: Use `concurrency: { group: ${{ github.workflow }}-${{ github.ref }}, cancel-in-progress: true }` to cancel stale PR runs immediately, plus built-in dependency caching (`cache: 'pnpm'` / `cache: 'pip'`).
- **Keyless Cloud Deploys**: Use GitHub OIDC (`id-token: write`) for AWS/GCP/Azure instead of long-lived static secret keys.
- **Repo Security Baseline**: Enable Branch Protection on `main` (require passing CI + review), Secret Scanning + Push Protection, Dependabot alerts/updates, and CodeQL static analysis.

Consult `references/github-cli-and-actions-blueprints.md` for copy-paste `gh` recipes, Git rescue commands, and hardened CI/CD YAML templates.
