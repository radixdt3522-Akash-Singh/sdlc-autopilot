# Stack Playbook: Flutter (iOS / Android / Web)

## Recommended Folder Structure
```text
lib/
├── core/               # Theme tokens, router, network client, error types
├── features/
│   └── <feature>/
│       ├── data/       # Repositories & DTOs
│       ├── domain/     # Entities & use-cases
│       └── presentation/ # Widgets & state (Riverpod/Bloc)
└── main.dart
test/
├── unit/
├── widget/
└── integration_test/
```

## Lint, Format, Typecheck & Test Tools
- **Lint/Format:** `flutter analyze` + `dart format --output=none --set-exit-if-changed .`
- **Unit/Widget:** `flutter test --coverage`
- **E2E:** `integration_test` or `maestro`

## CI Snippet
```yaml
- uses: subosito/flutter-action@v2
  with: { flutter-version: "3.24.x", channel: "stable" }
- run: flutter pub get && dart format --output=none --set-exit-if-changed . && flutter analyze && flutter test --coverage
```

## Common Pitfalls
- Storing tokens in `SharedPreferences` instead of `flutter_secure_storage`.
- Missing `const` constructors and keys on dynamic lists.
- Ignoring platform permissions (`Info.plist`, `AndroidManifest.xml`) and offline/timeout error states.
