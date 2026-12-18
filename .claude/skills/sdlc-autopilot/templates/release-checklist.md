# Release Checklist & Handover

**Release Version:** `v1.0.0` (SemVer)  
**Target Date:** `YYYY-MM-DD`  
**Release Owner:** `<Owner>`

---

## 1. Pre-Release Verification
- [ ] All `Must` requirements (`REQ-*`) implemented and verified against acceptance criteria.
- [ ] Lint, typecheck, unit, integration, and E2E tests pass (`scripts/run_checks.sh`).
- [ ] Coverage meets or exceeds target (`≥ 80%`).
- [ ] Security review complete (`docs/sdlc/security-review.md`): OWASP Top 10, dependency audit, secret scan clean.
- [ ] CI/CD pipeline green on main branch.
- [ ] Environment variables and secrets documented in `.env.example` (no secrets committed).
- [ ] Database migrations tested forward and backward (if applicable).
- [ ] `README.md`, `CHANGELOG.md`, API docs, and user guide updated.

## 2. Release Execution
- [ ] Tag release in Git (`git tag -a v1.0.0 -m "Release v1.0.0"`).
- [ ] Deploy to production / publish artifact.
- [ ] Verify `/health` endpoint and smoke-test critical flows in production.

## 3. Handover Notes
- **Architecture & Key Decisions:** `<Summary + link to docs/sdlc/architecture.md>`
- **Operations & Monitoring:** `<Logs, alerts, dashboards, runbook>`
- **Rollback Procedure:** `<Exact command or step to revert>`

## 4. Known Issues & Limitations
- `<Issue or limitation 1>`

## 5. v2 Backlog
- `<Deferred Should/Could item or future enhancement>`
