# Task 3: Database Queries Specification

## Overview
Create query service using Flask-SQLAlchemy ORM to fetch log data grouped by project and hour. Full ORM approach with type-safe object access.

---

## Files to Create/Modify

### `app/services/query_service.py` (NEW)

**Required functions:**

#### 1. `get_dashboard_data()` - Main dashboard query

**Purpose:** Fetch logs from the last 48 hours, grouped by project and hour using ORM aggregations.

**Requirements:**
- Query last 48 hours of data (`LogEntry.run_at >= datetime.now() - timedelta(hours=48)`)
- Group results by: `script_name` AND `hour_start` (truncated timestamp to hour boundary)
- Aggregate counts per group using ORM methods:
  - `count()` for total_logs
  - `filter(LogEntry.succeeded == True).count()` for success_count
  - Total - Success = failure_count
- Return format: list of dictionaries with keys:
  - `script_name`: string
  - `hour_start`: datetime (start of the hour)
  - `total_logs`: integer
  - `success_count`: integer  
  - `failure_count`: integer

**ORM approach:**
```python
from sqlalchemy.orm import joinedload
from datetime import timedelta, datetime

logs = db.session.query(
    LogEntry.script_name,
    func.date_trunc('hour', LogEntry.run_at).label('hour_start'),
    func.count(LogEntry.id).label('total_logs')
).filter(
    LogEntry.run_at >= datetime.now() - timedelta(hours=48)
).group_by(
    LogEntry.script_name,
    func.date_trunc('hour', LogEntry.run_at)
).all()

# Convert to dict format with success/failure counts
```

#### 2. `get_hover_details(project_name, hour_start)` - Hover detail query

**Purpose:** Fetch individual log entries for a specific project and hour (for hover tooltip).

**Requirements:**
- Accept: `project_name` (string), `hour_start` (datetime)
- Return list of dictionaries with keys:
  - `run_at`: datetime
  - `succeeded`: boolean
  - `error_message`: string or None

**ORM approach:**
```python
logs = db.session.query(LogEntry).filter(
    LogEntry.script_name == project_name,
    LogEntry.run_at >= hour_start,
    LogEntry.run_at < hour_start + timedelta(hours=1)
).all()
# Convert to dict format: {'run_at': ..., 'succeeded': ..., 'error_message': ...}
```

---

## Acceptance Criteria

1. `app/services/query_service.py` exists with both required functions
2. `get_dashboard_data()` returns data grouped by project and hour for last 48 hours using ORM aggregations
3. `get_hover_details(project_name, hour_start)` returns individual log entries using ORM queries
4. Both functions use SQLAlchemy ORM (not raw SQL text())
5. Return formats match specifications exactly
6. Query results are converted to dictionaries for template rendering
