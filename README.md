# ATS Project

A FastAPI application with PostgreSQL async database and Alembic migrations.

## Setup

### Prerequisites
- Python 3.13+
- Docker and Docker Compose
- `uv` package manager

### Installation

1. **Install dependencies**
   ```bash
   uv sync
   ```

2. **Start PostgreSQL**
   ```bash
   docker-compose up -d
   ```

3. **Create database**
   ```bash
   createdb -h localhost -U postgres ats_db
   ```

4. **Run migrations**
   ```bash
   uv run alembic upgrade head
   ```

5. **Start the application**
   ```bash
   uvicorn main:app --reload
   ```

## Database Migrations

### Generate New Migration
```bash
uv run alembic revision --autogenerate -m "Description of changes"
```

### Run Migrations
```bash
# Apply all pending migrations
uv run alembic upgrade head

# Apply specific migration
uv run alembic upgrade <revision_id>

# Apply next migration only
uv run alembic upgrade +1
```

### Rollback Migrations
```bash
# Rollback to previous migration
uv run alembic downgrade -1

# Rollback to specific migration
uv run alembic downgrade <revision_id>

# Rollback all migrations
uv run alembic downgrade base
```

### Check Migration Status
```bash
# Show current migration status
uv run alembic current

# Show migration history
uv run alembic history

# Show pending migrations
uv run alembic show head
```

## Running Project

```bash
uv run uvicorn main:app --reload
```