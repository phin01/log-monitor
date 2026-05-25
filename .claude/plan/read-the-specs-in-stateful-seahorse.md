# Refactoring Proposal: Log Monitor Dashboard

## Context
Current `app.py` is a minimal working implementation that directly queries the database and renders templates. The specs define a more structured architecture with config separation, ORM models, query services, and static assets. This proposal outlines the **minimal changes** needed to meet all spec requirements without unnecessary complexity.

---

## Current State
- `app.py`: Single file with inline config, model definition, routes, and database initialization
- Missing: `.env.example`, `.gitignore`, `requirements.txt`
- Missing: Proper package structure (`app/config.py`, `app/models/`, `app/services/`)
- Missing: Templates directory structure
- Missing: Static assets (CSS, JS)

---

## Files to Create/Modify

### 1. Root Configuration Files (3 files)

| File | Action | Purpose |
|------|--------|---------|
| `.env.example` | NEW | Database credentials template |
| `.gitignore` | MODIFY | Add Python/Flask exclusions |
| `requirements.txt` | NEW | Dependencies: flask, sqlalchemy, psycopg2-binary |

### 2. App Package Structure (4 files)

#### `app/__init__.py` - MODIFIED
**Changes:**
- Import from `.models`, services  
- Define routes directly (no factory needed for this simple app)
- Call `db.create_all()` once at module load time

#### `app/config.py` - NEW (simplified)
**Content:**
```python
import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

db = SQLAlchemy()
DATABASE_URL = os.getenv("DATABASE_URL")
```

#### `app/models/__init__.py` - NEW
**Content:**
```python
from app.models.log_entry import LogEntry

__all__ = ['LogEntry']
```

#### `app/models/log_entry.py` - NEW
**Model:**
- Name: `LogEntry` (not ScriptRuns)
- Inherits from `db.Model` with `DeclarativeBase`
- Fields: `id`, `script_name`, `run_at`, `succeeded`, `error_message`
- Table name: `logging.script_runs`

#### `app/services/query_service.py` - NEW
**Functions:**
1. `get_dashboard_data()` - Returns list of dicts with project/hour aggregations (last 48h)
2. `get_hover_details(project_name, hour_start)` - Returns individual log entries for tooltip

### 3. Templates (2 files)

#### `templates/base.html` - NEW
- Base layout with header, main content block, footer/script include

#### `templates/dashboard.html` - MODIFIED
**Changes:**
- Extend `base.html`
- Display project status bars (color-coded: green/orange/red based on failure ratio)
- Include hover tooltip functionality
- Embed JavaScript for auto-refresh every 15 minutes

### 4. Static Assets (2 files)

#### `static/css/dashboard.css` - NEW
- Color variables, layout grid, status bar styles, tooltips, responsive design

#### `static/js/dashboard.js` - NEW
- Manual refresh button handler
- Auto-refresh: `setInterval(window.location.reload(), 900000)` (15 minutes)
- Error handling with try/except

---

## Implementation Order

1. Create root config files (`.env.example`, `.gitignore`, `requirements.txt`)
2. Create `app/config.py` and `app/models/__init__.py`
3. Define model in `app/models/log_entry.py`
4. Create query service in `app/services/query_service.py`
5. Refactor `app/__init__.py` to use factory pattern + routes
6. Create template structure (`templates/base.html`, `templates/dashboard.html`)
7. Add static directories and assets (CSS, JS)

---

## Verification Steps

1. Run app: `python app/__init__.py`
2. Visit http://localhost:5000/dashboard
3. Verify status bars display with correct colors
4. Hover over status bar to see tooltip with individual entries
5. Click manual refresh button
6. Wait 15 minutes for auto-refresh (or verify via browser console)

---

## Key Differences from Current app.py

| Aspect | Current | Refactored |
|--------|---------|------------|
| Config | Inline in `app.py` | Separate `app/config.py` (just DB URL) |
| Model name | `ScriptRuns` | `LogEntry` (matches spec) |
| Query method | Direct ORM query in route | Service layer (`query_service.py`) |
| Templates | Single file with inline JS | Separated base + dashboard templates |
| Static assets | None | CSS + JS files |
| DB init | Inline at startup | `db.create_all()` in `create_app()` |

## Correct Flask-SQLAlchemy Pattern (matches current working app.py)

```python
# config.py
from flask_sqlalchemy import SQLAlchemy
load_dotenv()
db = SQLAlchemy()  # NOT db = SQLAlchemy(Config)
DATABASE_URL = os.getenv("DATABASE_URL")

# __init__.py
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL
db.init_app(app)
with app.app_context():
    db.create_all()
```

---

## Unresolved Questions

1. Should the model use SQLAlchemy 2.0 `Mapped`/`mapped_column` syntax or legacy `Column`? (Current app.py uses 2.0 style)
2. What exact database schema exists for `logging.script_runs` table? Need to verify column names match spec.
3. Should tooltips be implemented with CSS-only hover or require additional HTML structure?
