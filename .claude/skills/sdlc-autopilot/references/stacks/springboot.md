# Stack Playbook: Java / Kotlin (Spring Boot)

## Recommended Folder Structure
```text
src/main/java/com/example/app/
├── config/          # Security, CORS, OpenAPI, Jackson
├── controller/      # REST controllers + @Valid DTOs
├── service/         # @Service business logic
├── repository/      # Spring Data JPA repositories
├── model/           # Entities
└── exception/       # @RestControllerAdvice global handler
src/main/resources/
├── application.yml
└── db/migration/    # Flyway / Liquibase SQL migrations
src/test/java/...
```

## Lint, Format, Typecheck & Test Tools
- **Lint/Format:** Spotless / Checkstyle (`./gradlew check` or `mvn verify`)
- **Test & Coverage:** JUnit 5 + Mockito + Testcontainers + JaCoCo

## CI Snippet
```yaml
- uses: actions/setup-java@v4
  with: { distribution: "temurin", java-version: "21", cache: "gradle" }
- run: ./gradlew check test jacocoTestReport
```

## Common Pitfalls
- Returning JPA entities directly from controllers instead of DTOs (causes lazy-loading / data-leak issues).
- Disabling CSRF/auth globally in `SecurityFilterChain` instead of explicit route matchers.
- Using `spring.jpa.hibernate.ddl-auto=update` in production instead of Flyway/Liquibase migrations.
