# Log Monitor Dashboard

Flask web dashboard that visualizes the last 48 hours of script run history from a shared PostgreSQL table, grouped by script and hour. Each script gets a row with a color-coded status grid: green for all-success hours, yellow for mixed, red for all-failed, gray for no runs. Hovering a bar shows a tooltip with the individual runs in that hour, including timestamps, success state, and any error message. LAN-only, no auth.

Inspired by https://www.githubstatus.com/

## Stack

Python, Flask, Flask-SQLAlchemy. PostgreSQL (db `sptraffic`, schema `logging`, table `script_runs`). Jinja templates, vanilla JS, plain CSS.

## Run

```bash
# from repo root
.venv\Scripts\Activate.ps1   # Windows; or `source .venv/bin/activate` on *nix
pip install -r requirements.txt
cp .env.example .env         # then set DATABASE_URL
python run.py                # http://127.0.0.1:5000/dashboard
```

The `logging` schema must already exist in Postgres — `db.create_all()` only creates the table, not the schema.

## Implementation

- `app/__init__.py` — app factory; `db.create_all()` runs at startup.
- `app/models.py` — `LogEntry` mapped to `logging.script_runs`.
- `app/services/query_service.py` — 48h-by-hour aggregation, inlines per-hour run rows into the dashboard payload so tooltips render client-side with no extra request.
- `app/routes.py` — `/dashboard` (active). `/dashboard/hover` is unused but kept for a possible future lazy-load refactor.
- `app/templates/`, `app/static/` — Jinja + vanilla JS. Dashboard auto-reloads every 15 min (`dashboard.js`).

## See also

- `AGENTS.md` — repo-specific gotchas and traps for future agents.
- `CLAUDE.md` — project purpose, arch overview, and tech constraints.
