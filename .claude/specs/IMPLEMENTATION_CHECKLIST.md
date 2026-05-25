# Implementation Checklist

## Task 1: Project Setup
- [ ] Create `.env.example` with DATABASE_URL placeholder
- [ ] Update `.gitignore` with Python/Flask exclusions
- [ ] Update `requirements.txt` with Flask, SQLAlchemy, psycopg2-binary

**Acceptance Criteria:**
- All files exist and are properly formatted
- No code snippets in spec files

---

## Task 2: Database Configuration & Models
- [ ] Create `app/config.py` with DATABASE_URL loading
- [ ] Create `app/models/__init__.py` with LogEntry export
- [ ] Create `app/models/log_entry.py` with LogEntry model

**Acceptance Criteria:**
- Config loads from environment variables
- Model has all required fields (id, project_name, timestamp, success, error_message)
- Models inherit from SQLAlchemy Base

---

## Task 3: Database Queries
- [ ] Create `app/services/query_service.py`
- [ ] Implement `get_dashboard_data()` function
- [ ] Implement `get_hover_details(project_name, hour_start)` function

**Acceptance Criteria:**
- Both functions use SQLAlchemy text() for SQL queries
- Return formats match specifications exactly

---

## Task 4: Flask Routes & Templates
- [ ] Update `app/__init__.py` with routes and DB init
- [ ] Create `templates/base.html` base template
- [ ] Create `templates/dashboard.html` dashboard page
- [ ] Create `static/js/dashboard.js` auto-refresh script

**Acceptance Criteria:**
- Flask app creates correctly with `/dashboard` route
- Templates extend each other properly
- JavaScript implements 15-minute refresh

---

## Task 5: Styling (CSS)
- [ ] Create `static/css/dashboard.css`

**Acceptance Criteria:**
- Status bars color-coded (green/orange/red)
- Responsive grid layout for projects
- Hover tooltip styling implemented

---

## Task 6: JavaScript Auto-refresh
- [ ] Implement auto-refresh in `templates/dashboard.html`
- [ ] Add manual refresh button

**Acceptance Criteria:**
- Refresh triggers every 15 minutes automatically
- Manual refresh button works as fallback
