# Task 2: Database Configuration & Models Specification

## Overview
Create Flask-SQLAlchemy configuration and ORM model for log entries. Using full ORM (not raw SQL) for type safety and cleaner API.

---

## Files to Create/Modify

### 1. `app/config.py` (NEW)
Configuration module with Flask-SQLAlchemy integration.

**Required content:**
- Import `os`, `dotenv`, `Flask`, `SQLAlchemy` from flask_sqlalchemy
- Load `.env` file using `load_dotenv()`
- Define `Config` class with:
  - `SQLALCHEMY_DATABASE_URI` from environment variable (DATABASE_URL)
  - `SQLALCHEMY_TRACK_MODIFICATIONS = False`
- Create `db = SQLAlchemy(Config)` singleton instance

### 2. `app/models/__init__.py` (NEW)
Package initialization file that exports models.

**Required content:**
```python
from app.models.log_entry import LogEntry

__all__ = ['LogEntry']
```

### 3. `app/models/log_entry.py` (NEW)
SQLAlchemy ORM model for log entries.

**Model requirements:**
- Model name: `LogEntry`
- Inherits from `db.Model`
- Primary key: auto-incrementing integer (`id`)
- Fields:
  - `script_name`: String(255), nullable=False
  - `run_at`: DateTime, nullable=False (default: current timestamp)
  - `succeeded`: Boolean, nullable=False (default: True)
  - `error_message`: Text, nullable=True
- Table name: `logging.script_runs`

---

## Acceptance Criteria

1. `app/config.py` exists with Flask-SQLAlchemy integration (`db = SQLAlchemy(Config)`)
2. `app/models/__init__.py` exports the LogEntry model
3. `app/models/log_entry.py` defines LogEntry inheriting from `db.Model` with all required fields
4. All models inherit from db.Model (not raw SQLAlchemy Base)
5. Database initialization calls `db.create_all()` once at app startup (read-only, no per-request commits needed)
