# Stack Playbook: Go (API / CLI)

## Recommended Folder Structure
```text
cmd/
└── app/main.go          # Entrypoint, CLI flags, graceful shutdown
internal/
├── config/              # Env parsing
├── handler/             # HTTP handlers or CLI commands
├── service/             # Business logic
└── store/               # DB queries (sqlc / pgx)
migrations/              # goose / golang-migrate SQL files
```

## Lint, Format, Typecheck & Test Tools
- **Format & Vet:** `gofmt -l .` + `go vet ./...`
- **Lint:** `golangci-lint run`
- **Test & Coverage:** `go test -race -coverprofile=coverage.out ./...`

## CI Snippet
```yaml
- uses: actions/setup-go@v5
  with: { go-version: "1.23" }
- run: go vet ./... && go test -race -coverprofile=coverage.out ./... && go build ./...
```

## Common Pitfalls
- Ignoring `context.Context` cancellation and HTTP server `ReadHeaderTimeout` / graceful shutdown.
- Returning raw DB errors to clients instead of mapped domain errors.
- Not running `go test -race` in CI.
