# Container & CI/CD Hardening Quick Reference

## 1. Safe GitHub Actions Untrusted Input Pattern
**Vulnerable (Script Injection):**
```yaml
- run: echo "PR: ${{ github.event.pull_request.title }}"
```
**Safe (Environment Variable Binding):**
```yaml
- env:
    PR_TITLE: ${{ github.event.pull_request.title }}
  run: printf 'PR: %s\n' "$PR_TITLE"
```

## 2. Hardened Container Checklist
- [ ] Pinned base image version (no `:latest`)
- [ ] Non-root `USER` set before `CMD`/`ENTRYPOINT`
- [ ] `.dockerignore` excludes `.git`, `.env`, `node_modules`, and private keys
- [ ] Zero secrets in `ENV`, `ARG`, or `COPY` layers
- [ ] `HEALTHCHECK` defined + clean `SIGTERM` signal handling
