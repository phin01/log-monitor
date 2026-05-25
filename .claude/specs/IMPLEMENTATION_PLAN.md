# Log Monitor Dashboard - Implementation Plan

## Overview
Create a Flask-based web dashboard that displays log data from PostgreSQL, grouped by project and hour (last 48 hours), with color-coded status bars and hover details.

---

## Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Framework | Python + Flask | User already uses Python; simple to deploy locally |
| Templates | Jinja2 (separate files) | Standard approach, good for learning |
| Layout | Standard Flask (`app.py`, `templates/`, `static/`) | Best practices, scalable |
| DB Access | SQLAlchemy `text()` | Simplicity without ORM overhead |
| Auth | None (internal use only) | No confidential data |
| Refresh | JavaScript polling every 15 min | Simplest approach for this use case |
| Styling | Plain HTML/CSS | No dependencies, easy to host locally |
| Colors | Green/Orange/Red traffic lights | Universally understood |

---

## Database Schema Assumptions

Based on user description, the source table has:
- `project_name` (VARCHAR)
- `timestamp` (TIMESTAMP)
- `success` (BOOLEAN)
- `error_message` (TEXT)

Logs are inserted every 15 minutes.

---

## Implementation Tasks

### Task 1: Project Setup
**Files:**
- `.env.example` ✅ (created above)
- `.gitignore`
- `requirements.txt`

**Actions:**
- Create `.env.example` with DATABASE_URL placeholder
- Add standard Flask project files to `.gitignore`
- List dependencies in `requirements.txt`

---

### Task 2: Database Configuration & Models
**Files:**
- `app/config.py`
- `app/models/__init__.py`
- `app/models/log_entry.py`

**Actions:**
- Create config module with DATABASE_URL loading from `.env`
- Create LogEntry model (SQLAlchemy, using `text()` for queries)
- Add database initialization logic

---

### Task 3: Database Queries
**Files:**
- `app/services/query_service.py`

**Actions:**
- Query logs grouped by project and hour (last 48 hours)
- Aggregate success/failure counts per hour per project
- Return data in format suitable for dashboard rendering
- Add hover detail query (get individual log entries for a specific hour/project)

---

### Task 4: Flask Routes & Templates
**Files:**
- `app/__init__.py`
- `templates/base.html`
- `templates/dashboard.html`

**Actions:**
- Create Flask app with `/dashboard` route
- Build base template with CSS and JavaScript structure
- Create dashboard template with status bar layout
- Implement hover tooltip for error messages

---

### Task 5: Styling (CSS)
**Files:**
- `static/css/dashboard.css`

**Actions:**
- Style status bars (green/orange/red based on failure ratio)
- Layout projects in columns or grid
- Hover effects and tooltip styling
- Responsive design for different screen sizes

---

### Task 6: JavaScript Auto-refresh
**Files:**
- `templates/dashboard.html` (embedded script)

**Actions:**
- Implement polling function that reloads page every 15 minutes
- Add manual refresh button as fallback

---

## File Structure

```
log-monitor/
├── .env.example
├── .gitignore
├── requirements.txt
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── models/
│   │   └── __init__.py
│   └── services/
│       └── query_service.py
├── templates/
│   ├── base.html
│   └── dashboard.html
└── static/
    └── css/
        └── dashboard.css
```

---

## Next Steps

1. Answer unresolved questions:
   - PostgreSQL host, port, database name, username, password?
   - How many hours per day to show (e.g., 24h for last day)?

2. Begin implementation starting with Task 1 (Project Setup)
