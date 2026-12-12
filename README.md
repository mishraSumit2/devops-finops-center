# DevOps FinOps Center

Single pane of glass for DevOps cost, infrastructure, CI/CD, Kubernetes, Docker, services, health, optimization.

## Quick Start
```bash
cp .env.example .env
docker compose up --build
```
- Frontend: http://localhost:3010 (mapped from container 80; adjust if 3000 occupied)
- API: http://localhost:8000
- Frontend via Docker: http://localhost:3010
- API Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

## Architecture
- Frontend: React + Vite + TypeScript + Recharts
- Backend: FastAPI + SQLAlchemy + Pydantic
- DB: PostgreSQL, Cache: Redis
- Provider Adapters: DigitalOcean, GitHub, Kubernetes, Docker (extensible to AWS/GCP/Azure)

## Demo Mode
Works without credentials; seeded realistic data. Marked as `demo`, `estimated`, `allocated` where appropriate. Never fabricates actual billing.

## API
- `GET /api/overview` - KPIs
- `GET /api/costs/trends?days=30`
- `GET /api/infrastructure/droplets`
- `GET /api/github/workflows`
- `GET /api/services`
- `GET /api/kubernetes/pods`
- `GET /api/docker/containers`
- `GET /api/optimization`
- `GET /api/budgets`
- `GET /api/alerts`
- `/health`, `/ready`, `/metrics`

## Env
```
DATABASE_URL=postgresql://finops:finops@postgres:5432/finops
REDIS_URL=redis://redis:6379/0
DIGITALOCEAN_TOKEN=
GITHUB_TOKEN=
GITHUB_ORG=
DEMO_MODE=true
```

## Adding a Provider
1. Create `backend/app/integrations/<provider>.py` extending `ProviderAdapter`
2. Implement `get_resources/get_costs/get_usage/get_health/get_metadata`
3. Register in API.

## Kubernetes
See `deploy/kubernetes/` - manifests for Namespace, Deployment, Service, ConfigMap, Secret, Ingress, PVC, RBAC.

## Testing
```bash
docker compose exec backend pytest -v
```

## Port Notes
- Backend 8000, Frontend 3010 (host), Postgres 5434, Redis 6379. If ports collide, edit docker-compose.yml.
- Verify: `curl http://localhost:8000/health` and `curl http://localhost:3010/api/overview`
