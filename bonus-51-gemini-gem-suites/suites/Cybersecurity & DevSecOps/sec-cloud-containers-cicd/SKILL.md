---
name: sec-cloud-containers-cicd
description: Cloud, container, and CI/CD pipeline defensive hardening covering non-root minimal Dockerfiles, pinned GitHub Actions, OIDC keyless authentication, secret rotation, dependency/SBOM supply-chain hygiene, and automated static configuration auditing. Use when hardening Dockerfiles, CI workflows, or cloud deployments.
---

# Cloud, Container & CI/CD Security Hardening

Most modern breaches enter not through exotic zero-days, but through **over-privileged cloud keys, root containers, unpinned CI actions, and leaked secrets**. Lock down the delivery pipeline systematically.

## 1. Hardened Container Standards (Docker / OCI)

- **Multi-Stage Builds + Minimal Runtime**: Never ship compilers, curl/netcat, or dev dependencies in production images.
- **Run as Non-Root (`USER appuser`)**: Explicitly switch away from root `UID 0`; drop Linux capabilities (`--cap-drop=ALL`) and use read-only root filesystems where possible.
- **Pin Base Image Tags / Digests**: Avoid mutable `:latest` tags in production `Dockerfile`s—pin exact minor versions or SHA256 digests.
- **Zero Build-Time Secret Leaks**: Never bake secrets into `ENV` or `ARG` (they persist inside image layers!). Mount build secrets ephemerally (`--mount=type=secret`) and inject runtime secrets via secret managers.

## 2. Hardened CI/CD & Supply-Chain Defense

- Declare top-level `permissions: { contents: read }` in every GitHub Actions workflow.
- Pin third-party actions to full 40-char commit SHAs (`uses: org/action@<sha> # vX.Y.Z`).
- Pass untrusted event payloads (`github.event.pull_request.title`, issue bodies) strictly via `env:` variables—never inline `${{ ... }}` inside `run:` shell scripts!
- Use lockfiles (`--frozen-lockfile` / `pip --require-hashes`), enable Dependabot + Secret Scanning + Push Protection, and use **OIDC keyless federation** instead of static cloud access keys.

## 3. Bundled Static Config Auditor

Run `scripts/security_config_audit.py <project_dir>` (pure Python 3) to automatically scan Dockerfiles, GitHub Actions YAML workflows, and web configs for root containers, `:latest` tags, missing workflow permissions, inline script injection risks, and permissive CORS!

Consult `references/container-and-cicd-hardening.md` for hardened templates.
