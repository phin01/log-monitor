# Task 2: Database Configuration & Models Specification

## Overview
Create database configuration module and SQLAlchemy model for log entries.

---

## Files to Create/Modify

### 1. `app/config.py` (NEW)
Configuration module that loads DATABASE_URL from environment variables.

**Required content:**
- Import `os`, `dotenv`
- Load `.env` file using `load_dotenv()`
- Define `Config` class with:
  - `DATABASE_URL` from environment variable
  - `SECRET_KEY` (placeholder for future use)
- Create `Base` class inheriting from SQLAlchemy `declarative_base()`

### 2. `app/models/__init__.py` (NEW)
Package initialization file that exports models.

**Required content:**
```python
from app.models.log_entry import LogEntry

__all__ = ['LogEntry']
```

### 3. `app/models/log_entry.py` (NEW)
SQLAlchemy model for log entries.

**Model requirements:**
- Model name: `LogEntry`
- Primary key: auto-incrementing integer (`id`)
- Fields:
  - `project_name`: VARCHAR(255), nullable=False
  - `timestamp`: TIMESTAMP, nullable=False (default: current timestamp)
  - `success`: BOOLEAN, nullable=False (default: True)
  - `error_message`: TEXT, nullable=True
- Table name: `log_entries`

---

## Acceptance Criteria

1. `app/config.py` exists and successfully loads DATABASE_URL from environment variables
2. `app/models/__init__.py` exports the LogEntry model
3. `app/models/log_entry.py` defines LogEntry with all required fields (id, project_name, timestamp, success, error_message)
4. All models inherit from SQLAlchemy Base class
5. Database initialization logic is included in config or a separate init function
