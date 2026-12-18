# Architecture — todo-app

```mermaid
flowchart LR
  User --> NextJS["Next.js App Router"]
  NextJS --> Prisma["Prisma ORM"]
  Prisma --> Postgres["PostgreSQL"]
```

- **Playbook:** `references/stacks/nextjs.md`
- **Environments:** `local`, `staging`, `production`
