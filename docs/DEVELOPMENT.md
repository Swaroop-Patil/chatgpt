# Developer Guide

## Principles

- Keep UI, domain logic, infrastructure, persistence, and services separate.
- Add dependencies only when they remove meaningful operational risk or complexity.
- Prefer async I/O in backend workflows and background workers for long-running video tasks.
- Keep Electron's renderer isolated from Node and expose only deliberate preload APIs.

## Backend lifecycle

`apps.backend.app.main` creates the FastAPI app, configures logging, initializes SQLite during lifespan startup, and registers global error handling. Repositories own SQL; services coordinate use cases.

## Desktop lifecycle

Electron opens the Vite renderer during development and static HTML in production. The renderer uses typed API clients in `src/renderer/services` to communicate with FastAPI.

## Future milestones

- Scene segmentation domain model.
- Timeline generation service.
- Asset catalog and media hashing.
- FFmpeg render workers.
- AI orchestration adapters behind application ports.
