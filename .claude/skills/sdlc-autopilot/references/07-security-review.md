# Phase 7: Security & Quality Review

**Gate:** No — Execute autonomously; resolve all Critical/High findings before advancing.

## Entry Criteria
- `current_phase == 7` and Phase 6 tests pass.

## Execution Steps

### 1. OWASP Top 10 & Authz Checklist (`docs/sdlc/security-review.md`)
Audit the codebase and document findings against:
- **A01 Broken Access Control:** Authz checks enforced server-side on every protected route/resource; IDOR prevented.
- **A02 Cryptographic Failures:** Passwords hashed (bcrypt/argon2), TLS in transit, no weak hashes for secrets.
- **A03 Injection:** Parameterized queries/ORM, output escaping, safe subprocess execution (no shell injection).
- **A04 Insecure Design & Rate Limiting:** Rate limiting on auth/public endpoints, sensible payload size limits.
- **A05 Security Misconfiguration:** Secure headers (CSP/HSTS/CORS), debug mode off in prod, least-privilege defaults.
- **A07 Auth Failures:** Strong session/JWT validation, token expiry, CSRF protection if cookie-based.
- **A09 Logging & Monitoring:** No PII/secrets in logs; auth failures and anomalies logged.

### 2. Dependency Audit, License & Secret Scan
- Run `sh <skill-dir>/scripts/security_scan.sh .` to scan for tracked `.env` files, hardcoded secret patterns, and ecosystem dependency vulnerabilities (`npm audit`, `pip-audit`, `govulncheck`, `cargo audit`).
- Run `sh <skill-dir>/scripts/license_check.sh .` to flag GPL/AGPL packages if building a commercial/proprietary product.
- If privacy/regulatory rules apply, verify against `references/compliance.md` (GDPR, India DPDP Act, cookie consent, privacy policy, accessibility statement).

### 3. Self-Review Code Quality Pass
Check the codebase for:
- Duplicated logic, overly complex functions, dead code, or unhandled promise/error rejections.
- Compliance with `docs/sdlc/architecture.md` and `docs/sdlc/API-spec.md`.
- Fix any Critical/High issues and re-run `scripts/run_checks.sh` to confirm no regressions.

## Exit Criteria
1. `docs/sdlc/security-review.md` exists with OWASP Top 10, dependency audit, secret scan, and code-review results.
2. Zero unresolved Critical/High vulnerabilities or leaked secrets.
3. Run `python3 <skill-dir>/scripts/check_gate.py --phase 7`.
4. Post a short status update (`Done`, `Next`, `Blockers`) and advance `current_phase` to `8`.
