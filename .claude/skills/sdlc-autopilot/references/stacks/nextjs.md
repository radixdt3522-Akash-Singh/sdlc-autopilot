# Stack Playbook: Next.js (App Router + TypeScript)

## Recommended Folder Structure
```text
src/
├── app/
│   ├── (auth)/          # Route groups
│   ├── api/health/      # Health endpoint
│   ├── layout.tsx
│   └── page.tsx
├── components/ui/       # Reusable accessible primitives
├── lib/                 # DB client, auth helpers, env validation
├── services/            # Server-only domain logic
└── types/
tests/
├── unit/                # Vitest + Testing Library
└── e2e/                 # Playwright
```

## Lint, Format, Typecheck & Test Tools
- **Lint/Format:** `eslint` (`eslint-config-next`) + `prettier`
- **Typecheck:** `tsc --noEmit`
- **Unit/Component:** `vitest` + `@testing-library/react`
- **E2E & A11y:** `playwright` + `@axe-core/playwright`

## CI Snippet
```yaml
- uses: actions/setup-node@v4
  with: { node-version: "20", cache: "npm" }
- run: npm ci && npm run lint && npm run typecheck && npm run build && npm test
```

## Common Pitfalls
- Leaking server secrets into Client Components (never prefix secrets with `NEXT_PUBLIC_`).
- Missing `'use client'` boundaries or hydrating mismatched dates/random IDs.
- Skipping Server Action / Route Handler input validation and authz checks.
