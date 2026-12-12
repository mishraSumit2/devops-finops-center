.PHONY: up down build logs seed test lint

up:
	docker compose up -d --build

down:
	docker compose down -v

build:
	docker compose build

logs:
	docker compose logs -f

seed:
	docker compose exec backend python -m app.core.seed

test:
	docker compose exec backend pytest -v

lint:
	docker compose exec backend ruff check .
	docker compose exec frontend npm run lint

ps:
	docker compose ps
