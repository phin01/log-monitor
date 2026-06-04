# AGENTS.md

Repo-specific gotchas. See `CLAUDE.md` for project purpose; this file corrects the parts of CLAUDE.md that are stale.

## Run it

- `python run.py` (Flask debug, auto-reload). Dashboard at `/dashboard`; there is no `/` route. `/dashboard/hover` returns JSON for tooltips.
- `run.py` does `from app import create_app`, which resolves to the **`app/` package** (`app/__init__.py`). The file `app.py` at the repo root is a stale single-file prototype — it is **not loaded**. Edit under `app/`, never the root `app.py`.
- Always activate `.venv` before any `python`/`pip` call. Adding new dependencies is disallowed (CLAUDE.md hard constraint).

## Database

- **PostgreSQL**, not SQLite (CLAUDE.md is wrong on this). Connection via `DATABASE_URL` in `.env` (see `.env.example`). DB `sptraffic`, schema `logging`, table `script_runs` (full schema in `.claude/plans/DATABASE_SCHEMA.md`).
- `db.create_all()` in `app/__init__.py` creates the table but **not** the `logging` schema — the schema must already exist in Postgres before first run, otherwise startup fails.
- `python-dotenv` is imported by `config.py` (and the stale root `app.py`) but is **missing from `requirements.txt`**. It is already installed in `.venv`; do not "fix" `requirements.txt` unless explicitly asked, since adding deps is disallowed.

## Layout that matters

- `app/__init__.py` — app factory + `db` singleton; routes are imported inside `app_context()`.
- `app/routes.py` — uses `current_app` directly (no Blueprint).
- `app/services/query_service.py` — 48h-by-hour aggregation; queries Postgres per-hour in a loop (N+1-ish, intentional for now).
- `app/models.py` — `LogEntry` mapped to `logging.script_runs`.

## Tests / lint / typecheck

None configured. No pytest, no linter, no CI. CLAUDE.md hints at testing but nothing is wired up — do not invent commands or claim to have run tests.

## Misc

- `*.png` is gitignored; `current*.png` / `target.png` are local design-comparison refs, not assets.
