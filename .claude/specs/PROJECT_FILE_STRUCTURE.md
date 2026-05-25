# Project File Structure Specification

## Overview
Define the complete file structure for the Log Monitor Dashboard project.

---

## Complete Directory Tree

```
log-monitor/
├── .env.example                    # Database credentials template
├── .gitignore                      # Python/Flask exclusions
├── requirements.txt                # Python dependencies
├── IMPLEMENTATION_PLAN.md          # High-level project plan
│
├── app/                            # Flask application package
│   ├── __init__.py                 # App factory, routes, and db.create_all() init
│   ├── config.py                   # Configuration (loads from .env with Flask-SQLAlchemy)
│   └── models/                     # SQLAlchemy ORM models
│       ├── __init__.py             # Model exports
│       └── log_entry.py            # LogEntry model inheriting from db.Model
│
├── app/services/                   # Business logic layer
│   └── query_service.py            # Database queries using ORM
│
├── templates/                      # Jinja2 HTML templates
│   ├── base.html                   # Base template with layout
│   └── dashboard.html              # Main dashboard page
│
├── static/                         # Static assets
│   ├── css/                        # Custom CSS styles
│   │   └── dashboard.css           # Dashboard styling
│   └── js/                         # JavaScript files
│       └── dashboard.js            # Auto-refresh logic
│
└── .claude/                        # Claude-specific planning files
    ├── plan/
    │   └── IMPLEMENTATION_PLAN.md  # Original implementation plan
    └── specs/                      # Detailed task specifications
        ├── TASK_1_PROJECT_SETUP.md
        ├── TASK_2_DATABASE_CONFIG_AND_MODELS.md
        ├── TASK_3_DATABASE_QUERIES.md
        ├── TASK_4_FLASK_ROUTES_AND_TEMPLATES.md
        ├── TASK_5_STYLING_CSS.md
        └── TASK_6_JAVASCRIPT_AUTO_REFRESH.md
```

---

## File Descriptions

| Path | Type | Purpose |
|------|------|---------|
| `.env.example` | Config | Template for database credentials |
| `.gitignore` | Config | Python/Flask project exclusions |
| `requirements.txt` | Config | Python dependencies |
| `app/__init__.py` | App | Flask app factory, routes, DB init |
| `app/config.py` | Config | Configuration classes and settings |
| `app/models/log_entry.py` | Model | SQLAlchemy LogEntry model |
| `app/services/query_service.py` | Service | Database query functions |
| `templates/base.html` | Template | Base layout with blocks |
| `templates/dashboard.html` | Template | Dashboard page content |
| `static/css/dashboard.css` | Style | CSS styling for dashboard |
| `static/js/dashboard.js` | Script | Auto-refresh JavaScript |

---

## Acceptance Criteria

1. All files listed in the directory tree are created
2. File structure matches the specification exactly
3. No extra files or unnecessary directories
4. Package structure is correct (app/, templates/, static/)
5. All paths use forward slashes for cross-platform compatibility
