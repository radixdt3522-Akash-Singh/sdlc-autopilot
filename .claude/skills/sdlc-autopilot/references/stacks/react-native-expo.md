# Stack Playbook: React Native (Expo + TypeScript)

## Recommended Folder Structure
```text
app/                     # Expo Router screens
src/
├── components/          # Reusable accessible UI components
├── hooks/               # Custom hooks & React Query
├── services/            # API client, SecureStore auth
├── theme/               # Design tokens (colors, spacing, typography)
└── types/
__tests__/               # Jest + React Native Testing Library
```

## Lint, Format, Typecheck & Test Tools
- **Lint/Typecheck:** `eslint` + `tsc --noEmit`
- **Unit/Component:** `jest` (`jest-expo`) + `@testing-library/react-native`
- **E2E:** `maestro` or Detox

## CI Snippet
```yaml
- uses: actions/setup-node@v4
  with: { node-version: "20", cache: "npm" }
- run: npm ci && npm run lint && npm run typecheck && npm test
```

## Common Pitfalls
- Storing auth tokens in `AsyncStorage` instead of `expo-secure-store`.
- Missing `accessibilityLabel` / `accessibilityRole` on interactive Pressables.
- Hardcoding API URLs instead of `EXPO_PUBLIC_*` env config (never put secrets in `EXPO_PUBLIC_*`).
