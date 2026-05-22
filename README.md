# fastapi-production-template

> A production-ready FastAPI starter — async PostgreSQL, JWT auth with refresh tokens, Redis caching, Docker Compose, Alembic migrations, GitHub Actions CI. Clone and ship.

![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green) ![Python](https://img.shields.io/badge/python-3.12-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![CI](https://github.com/bhupendra05/fastapi-production-template/actions/workflows/ci.yml/badge.svg)

## Features

- **Async FastAPI** with Pydantic v2 validation
- **JWT auth** — register, login, refresh tokens, role-based access
- **Async PostgreSQL** with SQLAlchemy 2.0 + Alembic migrations
- **Redis** for caching and rate limiting
- **Docker + Docker Compose** — one command to run the full stack
- **GitHub Actions CI** — tests, lint (ruff), Docker build
- **Multi-stage Dockerfile** — minimal runtime image, non-root user
- **CORS, GZip, request timing** middleware
- **Environment-based config** via pydantic-settings

## Quick Start

```bash
# Clone this template
git clone https://github.com/bhupendra05/fastapi-production-template.git my-project
cd my-project

# Start with Docker Compose
cp .env.example .env
docker compose up -d

# API is ready at http://localhost:8000
# Docs at http://localhost:8000/docs
```

## Local Development (without Docker)

```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your local DB + Redis

# Run database migrations
alembic upgrade head

# Start dev server
uvicorn app.main:app --reload
```

## API Endpoints

```
POST   /api/v1/auth/register    Create account
POST   /api/v1/auth/login       Login → tokens
POST   /api/v1/auth/refresh     Refresh access token

GET    /api/v1/users/me         Get my profile
PATCH  /api/v1/users/me         Update my profile
GET    /api/v1/users/{id}       Get user by ID (superuser)

GET    /health                  Health check
GET    /docs                    Swagger UI (dev only)
```

## Project Structure

```
fastapi-production-template/
├── app/
│   ├── main.py              # App factory, middleware, routes
│   ├── core/
│   │   ├── config.py        # Pydantic-settings config
│   │   └── security.py      # JWT + bcrypt
│   ├── db/
│   │   └── session.py       # Async SQLAlchemy engine + session
│   ├── models/
│   │   └── user.py          # SQLAlchemy ORM models
│   ├── schemas/
│   │   └── user.py          # Pydantic request/response schemas
│   └── api/v1/
│       └── endpoints/
│           ├── auth.py      # Register, login, refresh
│           └── users.py     # User CRUD
├── tests/
├── .github/workflows/ci.yml
├── Dockerfile               # Multi-stage build
├── docker-compose.yml       # API + PostgreSQL + Redis
└── alembic.ini
```

## Configuration

All settings via environment variables (`.env`):

| Variable | Default | Description |
|----------|---------|-------------|
| `SECRET_KEY` | (required) | JWT signing key — run `openssl rand -hex 32` |
| `DATABASE_URL` | localhost | Async PostgreSQL URL |
| `REDIS_URL` | localhost | Redis connection URL |
| `ENVIRONMENT` | development | `development` / `staging` / `production` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | 30 | JWT access token TTL |
| `CORS_ORIGINS` | localhost | Allowed CORS origins |

## Running Tests

```bash
pytest tests/ -v
```

## Add Your Own Endpoints

1. Create `app/models/item.py` — SQLAlchemy model
2. Create `app/schemas/item.py` — Pydantic schemas
3. Create `app/api/v1/endpoints/items.py` — FastAPI router
4. Register in `app/api/v1/__init__.py`
5. `alembic revision --autogenerate -m "add items table"`

## License

MIT © bhupendra05
