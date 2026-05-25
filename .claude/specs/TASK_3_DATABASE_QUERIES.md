# Task 3: Database Queries Specification

## Overview
Create query service for fetching log data grouped by project and hour.

---

## Files to Create/Modify

### `app/services/query_service.py` (NEW)

**Required functions:**

#### 1. `get_dashboard_data()` - Main dashboard query

**Purpose:** Fetch logs from the last 48 hours, grouped by project and hour.

**Requirements:**
- Query last 48 hours of data
- Group results by: project_name AND hour (truncated timestamp)
- Aggregate counts per group: total_logs, success_count, failure_count
- Return format: list of dictionaries with keys:
  - `project_name`: string
  - `hour_start`: datetime (start of the hour)
  - `total_logs`: integer
  - `success_count`: integer  
  - `failure_count`: integer

**SQL approach:**
- Use SQLAlchemy `text()` for raw SQL queries
- GROUP BY project_name and DATE_TRUNC('hour', timestamp)
- COUNT(*) for total, SUM(CASE WHEN success THEN 1 ELSE 0 END) for success count

#### 2. `get_hover_details(project_name, hour_start)` - Hover detail query

**Purpose:** Fetch individual log entries for a specific project and hour (for hover tooltip).

**Requirements:**
- Accept: project_name (string), hour_start (datetime)
- Return list of dictionaries with keys:
  - `timestamp`: datetime
  - `success`: boolean
  - `error_message`: string or None

---

## Acceptance Criteria

1. `app/services/query_service.py` exists with both required functions
2. `get_dashboard_data()` returns data grouped by project and hour for last 48 hours
3. `get_hover_details(project_name, hour_start)` returns individual log entries
4. Both functions use SQLAlchemy text() for SQL queries (not ORM methods)
5. Return formats match specifications exactly
