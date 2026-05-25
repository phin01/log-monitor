# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Project Overview

**Log Monitor Dashboard** - A Flask-based web application that displays log data from a PostgreSQL database, grouped by project and hour (last 48 hours), with color-coded status bars showing success/failure trends.

### Purpose
Internal tool for monitoring logging output from other projects, accessible only on the local network. No authentication required.

---

## Architecture

```
log-monitor/
├── app/                    # Flask application
│   ├── __init__.py        # App factory and routes
│   ├── config.py          # Configuration (loads from .env)
│   ├── models/            # SQLAlchemy models
│   │   └── log_entry.py   # LogEntry model
│   └── services/          # Business logic
│       └── query_service.py  # Database queries
├── templates/             # Jinja2 HTML templates
│   ├── base.html          # Base template with layout
│   └── dashboard.html     # Main dashboard page
├── static/                # Static assets
│   └── css/               # Custom CSS styles
├── .env                   # Database credentials (not committed)
├── .env.example           # Template for credentials
├── requirements.txt       # Python dependencies
└── IMPLEMENTATION_PLAN.md # Project plan and decisions
```

---

## Tech Constraints

- Always work on the local .venv python virtual environment
- Do not include any additional dependencies
- When implementing a new feature, always test the acceptance criteria before moving to the next feature
- Development environment is **Windows 11**. Take that into consideration when navigating folders and using other CLI commands
- Use forward slashes `/` in all file paths for Windows compatibility (e.g., `app/__init__.py`, not `app\__init__.py`)

---

## Key Technologies

- **Backend**: Python 3 + Flask + SQLAlchemy
- **Database**: PostgreSQL (home lab, internal network)
- **Templates**: Jinja2
- **Styling**: Plain CSS (no external libraries)
- **Auto-refresh**: JavaScript polling every 15 minutes

---

## Database Schema

Source table structure:
- `project_name` (VARCHAR) - Name of the logging source
- `timestamp` (TIMESTAMP) - When the log was recorded
- `success` (BOOLEAN) - Whether execution succeeded
- `error_message` (TEXT) - Error details if failed

Logs are inserted every 15 minutes. Dashboard shows last 48 hours, grouped by hour per project.

---

## Status Bar Colors

| Color | Meaning |
|-------|---------|
| Green | All logs in hour were successful |
| Orange | Some failures (but not all) |
| Red | All logs in hour failed |

Hover over a status bar to see individual log entries and error messages.

---

## Common Commands

Use forward slashes `/` in all paths for Windows compatibility.

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app (development)
python app/__init__.py

# Access dashboard at http://localhost:5000/dashboard
```

---

## Environment Variables

See `.env.example` for template. Required variable:

- `DATABASE_URL` - PostgreSQL connection string in format: `postgresql://user:pass@host:port/dbname`

---

## Development Notes

- No authentication (internal use only)
- Auto-refresh via JavaScript polling every 15 minutes
- Standard Flask layout with Jinja2 templates
- Plain HTML/CSS styling, no external dependencies
