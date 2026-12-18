# Deployment — todo-app
- **Health:** `GET /api/health`
- **Deploy:** `docker build -t todo-app . && docker run -p 3000:3000 --env-file .env todo-app`
- **Rollback:** Redeploy previous image tag and run `npx prisma migrate resolve` if needed.
