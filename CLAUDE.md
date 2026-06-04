# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Project Overview

**Log Monitor Dashboard** - A Flask-based web application that displays log data from a PostgreSQL database, grouped by project and hour (last 48 hours), with color-coded status bars showing success/failure trends.

### Purpose
Internal tool for monitoring logging output from other projects, accessible only on the local network. No authentication required.

---

## Development Workflow
- Setup dependencies: `pip install -r requirements.txt` (after activating `.venv`)
- Run main app: `python run.py` (Flask debug, auto-reload)
- Testing: none wired up — there is no test directory, no pytest config, no CI. Do not invent commands.

## Architecture Overview
The application is a Flask app built around a factory pattern. Core concerns are separated into modules within the `app/` package:
- `app/__init__.py`: App factory (`create_app()`), `db` singleton, registers routes inside `app.app_context()` and runs `db.create_all()`.
- `app/models.py`: Defines the ORM model (`LogEntry`, mapped to `logging.script_runs`).
- `app/services/query_service.py`: Contains business logic — 48h-by-hour aggregation, isolated from routing and presentation.
- `app/routes.py`: Manages routes (`/dashboard`, `/dashboard/hover`) using `current_app` directly (no Blueprint). Note: `/dashboard/hover` is currently unused — the dashboard inlines per-hour run details into the page and JS renders tooltips client-side. Kept for a potential future lazy-load refactor.
- `config.py`: Loads `.env` and exposes `Config.SQLALCHEMY_DATABASE_URI`.

## Key Components
- Database: **PostgreSQL** (not SQLite), connection via `DATABASE_URL`. DB `sptraffic`, schema `logging`, table `script_runs`. See `.claude/plans/DATABASE_SCHEMA.md`. Note: `db.create_all()` will not create the `logging` schema itself — it must exist in Postgres before first run.
- Entry Point: `run.py` calls `from app import create_app`, which resolves to the `app/` **package** (`app/__init__.py`).

## Tech Constraints

- Always work on the local .venv python virtual environment
- Do not include any additional dependencies
- Follow PEP 8