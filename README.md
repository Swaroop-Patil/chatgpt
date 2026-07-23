# DocuForge AI

Production-grade desktop foundation for documentary video generation. This milestone intentionally excludes AI and establishes the cross-platform application shell, backend API, SQLite persistence, configuration, logging, testing, linting, Docker, and CI.

## Architecture

DocuForge follows Clean Architecture:

- `apps/desktop`: Electron + React + TypeScript UI.
- `apps/backend/app/api`: FastAPI HTTP surface and dependency providers.
- `apps/backend/app/application`: DTOs and use-case contracts.
- `apps/backend/app/domain`: framework-free domain entities.
- `apps/backend/app/infrastructure`: SQLite, logging, repositories, and external adapters.
- `apps/backend/app/services`: business orchestration services.

## Quick start

```bash
cp .env.example .env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
npm install
npm run dev
```

The backend runs at `http://127.0.0.1:8765/api/v1`. The renderer runs at `http://127.0.0.1:5173` in development.

## Commands

- `npm run dev` starts backend and desktop renderer.
- `npm run test` runs Vitest and Pytest.
- `npm run lint` runs ESLint and Ruff.
- `npm run format` runs Prettier and Black.
- `docker compose up --build` runs the backend container.

## Cross-platform notes

The project avoids shell-specific runtime paths and stores mutable data under configurable locations. FFmpeg integration is reserved for a later milestone and should be discovered from `PATH` or configured explicitly per OS.
