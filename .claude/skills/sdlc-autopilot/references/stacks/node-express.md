# Stack Playbook: Node.js + Express (TypeScript)

## Recommended Folder Structure
```text
src/
├── config/          # Env validation (zod/envalid)
├── routes/          # Express routers
├── controllers/     # HTTP request/response mapping
├── services/        # Business logic (unit-testable)
├── repositories/    # DB queries / Prisma / Drizzle
├── middleware/      # Auth, error handler, rate-limiter, request-id
├── types/           # Shared TypeScript interfaces
└── index.ts         # App bootstrap + /health
tests/
├── unit/
└── integration/
```

## Lint, Format, Typecheck & Test Tools
- **Lint/Format:** `eslint` + `prettier`
- **Typecheck:** `tsc --noEmit`
- **Validation:** `zod` for request bodies, params, and env vars
- **Test:** `vitest` or `jest` + `supertest` (for integration tests)

## CI Snippet
```yaml
- uses: actions/setup-node@v4
  with: { node-version: "20", cache: "npm" }
- run: npm ci && npm run lint && npm run typecheck && npm test -- --coverage
```

## Common Pitfalls
- Forgetting `express.json({ limit: '1mb' })` or centralized async error middleware (`next(err)`).
- Putting business logic directly in route handlers instead of `services/`.
- Missing `helmet`, `cors` allowlist, and `express-rate-limit` on auth endpoints.
