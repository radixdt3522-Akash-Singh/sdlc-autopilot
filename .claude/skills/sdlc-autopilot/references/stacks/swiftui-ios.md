# Stack Playbook: SwiftUI (iOS / macOS)

## Recommended Folder Structure
```text
App/
├── App.swift
├── Core/               # Networking, Keychain, DesignTokens, Logging (OSLog)
├── Features/
│   └── <Feature>/
│       ├── Models/
│       ├── ViewModels/ # @Observable / ObservableObject
│       └── Views/
├── Resources/          # Assets, Localizable.xcstrings
Tests/
├── UnitTests/          # Swift Testing / XCTest
└── UITests/            # XCUITest
```

## Lint, Format, Typecheck & Test Tools
- **Lint/Format:** `swiftlint` + `swiftformat`
- **Build & Test:** `xcodebuild test -scheme <Scheme> -destination 'platform=iOS Simulator,name=iPhone 16'`

## CI Snippet
```yaml
- uses: maxim-lobanov/setup-xcode@v1
  with: { xcode-version: "latest-stable" }
- run: swiftlint --strict && xcodebuild test -scheme App -destination 'platform=iOS Simulator,name=iPhone 16' -enableCodeCoverage YES
```

## Common Pitfalls
- Updating UI state off `@MainActor`.
- Storing sensitive tokens in `UserDefaults` instead of Keychain.
- Missing Dynamic Type, VoiceOver accessibility labels, and `Task` cancellation on `.disappear`.
