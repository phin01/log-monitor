# Database Schema Reference

## Source Table Structure

Based on the project description, the source table has:

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Primary key (auto-increment) |
| `project_name` | VARCHAR(255) | Name of the logging source |
| `timestamp` | TIMESTAMP | When the log was recorded |
| `success` | BOOLEAN | Whether execution succeeded |
| `error_message` | TEXT | Error details if failed |

---

## Query Examples

### Dashboard Data Query (Grouped by Project and Hour)

```sql
SELECT 
    project_name,
    DATE_TRUNC('hour', timestamp) as hour_start,
    COUNT(*) as total_logs,
    SUM(CASE WHEN success THEN 1 ELSE 0 END) as success_count,
    SUM(CASE WHEN NOT success THEN 1 ELSE 0 END) as failure_count
FROM log_entries
WHERE timestamp >= NOW() - INTERVAL '48 hours'
GROUP BY project_name, DATE_TRUNC('hour', timestamp)
ORDER BY project_name, hour_start DESC;
```

### Hover Details Query (Individual Logs for Specific Hour/Project)

```sql
SELECT 
    timestamp,
    success,
    error_message
FROM log_entries
WHERE project_name = :project_name
  AND timestamp >= :hour_start
  AND timestamp < :hour_end
ORDER BY timestamp DESC;
```

---

## Acceptance Criteria

1. Source table structure matches specification
2. Dashboard query groups by project and hour for last 48 hours
3. Hover details query returns individual log entries for specific filters
4. SQL queries use parameterized values (:project_name, :hour_start) where applicable
