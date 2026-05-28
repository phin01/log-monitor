# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Project Overview

**Log Monitor Dashboard** - A Flask-based web application that displays log data from a PostgreSQL database, grouped by project and hour (last 48 hours), with color-coded status bars showing success/failure trends.

### Purpose
Internal tool for monitoring logging output from other projects, accessible only on the local network. No authentication required.

---

## Development Workflow
- Setup dependencies: `pip install -r requirements.txt`
- Run main app: `python run.py`
- Testing: Check for explicit test commands within the codebase, or use dedicated testing tools like SQLAlchemy's session testing utilities.

## Architecture Overview
The application is a layered service built in Python/SQLAlchemy. Core concerns are separated into modules within the `app/` package:
- `app/models.py`: Defines data structures and ORM models (using SQLAlchemy).
- `app/services/query_service.py`: Contains complex business logic, isolated from routing and presentation layers.
- `app/routes.py`: Manages API endpoints and application request flow control.

## Key Components
- Database: Uses SQLAlchemy with SQLite. Connection settings are defined in `config.py`.
- Entry Point: The primary execution path is through `run.py`, which initializes the system, configures the database session, and executes service calls.

## Tech Constraints

- Always work on the local .venv python virtual environment
- Do not include any additional dependencies