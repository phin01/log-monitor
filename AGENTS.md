# AGENTS.md

Repo-specific gotchas. See `CLAUDE.md` for project purpose; this file is the compact quick-start and points out non-obvious traps. Both files are kept in sync.

## Run it

- `python run.py` (Flask debug, auto-reload). Dashboard at `/dashboard`; there is no `/` route. `/dashboard/hover` returns JSON for tooltips.
- `run.py` does `from app import create_app`, which resolves to the **`app/` package** (`app/__init__.py`). Edit there.
- Always activate `.venv` before any `python`/`pip` call. Adding new dependencies is disallowed (CLAUDE.md hard constraint).

## Database

- **PostgreSQL** connection via `DATABASE_URL` in `.env` (see `.env.example`). DB `sptraffic`, schema `logging`, table `script_runs` (full schema in `.claude/plans/DATABASE_SCHEMA.md`).
- `db.create_all()` in `app/__init__.py` creates the table but **not** the `logging` schema — the schema must already exist in Postgres before first run, otherwise startup fails.

## Layout that matters

- `app/__init__.py` — app factory + `db` singleton; routes are imported inside `app_context()`.
- `app/routes.py` — uses `current_app` directly (no Blueprint). Active: `/dashboard`. Dead: `/dashboard/hover` (kept for future lazy-load; see comment in `routes.py`).
- `app/services/query_service.py` — 48h-by-hour aggregation; queries Postgres per-hour in a loop (N+1-ish, intentional for now). `get_hover_details()` is currently unused (preload path) — see comment.
- `app/models.py` — `LogEntry` mapped to `logging.script_runs`.

## Tests / lint / typecheck

None configured. No pytest, no linter, no CI. Do not invent commands or claim to have run tests.

## Misc

- `*.png` is gitignored; `current*.png` / `target.png` are local design-comparison refs, not assets.
