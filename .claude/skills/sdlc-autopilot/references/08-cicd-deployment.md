# Phase 8: CI/CD & Deployment

**Gate:** No — Execute autonomously and advance once exit criteria pass.

## Entry Criteria
- `current_phase == 8` and Phase 7 security review is clean.

## Execution Steps

### 1. CI Pipeline Configuration
Create a CI workflow (using `templates/ci.yml` as a starting point, or matching existing CI) that runs on push/PR:
1. Dependency install (with lockfile/caching).
2. Lint & formatting check.
3. Type check & build.
4. Automated tests + coverage check.
5. Dependency security audit / secret scan.

### 2. Containerization & Environment Config
- Create a multi-stage `Dockerfile` and `.dockerignore` (starting from `templates/Dockerfile` and `templates/.dockerignore`) if deploying a service/web app.
- Verify `.env.example` (starting from `templates/.env.example`) lists every required environment variable with safe placeholder values and comments.
- Configure environment separation (`local`, `staging`, `production`) and an incident runbook (`docs/sdlc/runbook.md` from `templates/runbook.md`).

### 3. Deployment, Health Checks, Monitoring & Rollback (`docs/sdlc/deployment.md`)
Document and verify:
- **Health Checks:** `/health` (and `/ready` if DB-backed) returning service status.
- **Monitoring & Logging:** Structured JSON logs, metrics, Sentry error tracking, uptime checks, and alert rules (`docs/sdlc/observability.md` from `templates/observability.md`).
- **Dependabot / Renovate:** Add `.github/dependabot.yml` (from `templates/dependabot.yml`) for automated dependency updates.
- **Deploy Steps:** Exact commands/pipeline steps to deploy safely (including DB migrations before/during rollout).
- **Rollback Plan:** Exact steps to revert to the previous release and roll back migrations if needed.

### Optional Stack-Specific Guidance
- **Web (Static/SSR):** Build artifacts, CDN/edge headers, preview deployments.
- **Mobile:** Fastlane/EAS build config, signing secrets handling, store release track.
- **CLI:** Cross-platform release binaries (goreleaser/PyPI/npm) and checksums.

## Exit Criteria
1. CI workflow file exists and `docs/sdlc/deployment.md` documents env configs, deploy steps, health checks, monitoring, and rollback.
2. `bash <skill-dir>/scripts/run_checks.sh` passes.
3. Run `python3 <skill-dir>/scripts/check_gate.py --phase 8`.
4. Post a short status update (`Done`, `Next`, `Blockers`) and advance `current_phase` to `9`.
