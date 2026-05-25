# Database Schema Reference

## Source Table Structure

Based on the project description, the source table has:

| Column | Type | Description |
|--------|------|-------------|
| `id` | INTEGER | Primary key (auto-increment) |
| `script_name` | VARCHAR(255) | Name of the logging source |
| `run_at` | TIMESTAMP | When the log was recorded |
| `succeeded` | BOOLEAN | Whether execution succeeded |
| `error_message` | TEXT | Error details if failed |

---

## Query Examples

### Dashboard Data Query (Grouped by Project and Hour)

```sql
SELECT 
    script_name,
    DATE_TRUNC('hour', run_at) as hour_start,
    COUNT(*) as total_logs,
    SUM(CASE WHEN succeeded THEN 1 ELSE 0 END) as success_count,
    SUM(CASE WHEN NOT succeeded THEN 1 ELSE 0 END) as failure_count
FROM logging.script_runs
WHERE run_at >= NOW() - INTERVAL '48 hours'
GROUP BY script_name, DATE_TRUNC('hour', run_at)
ORDER BY script_name, hour_start DESC;
```

### Hover Details Query (Individual Logs for Specific Hour/Project)

```sql
SELECT 
    run_at,
    succeeded,
    error_message
FROM logging.script_runs
WHERE script_name = :script_name
  AND run_at >= :hour_start
  AND run_at < :hour_end
ORDER BY run_at DESC;
```

---

## Acceptance Criteria

1. Source table structure matches specification
2. Dashboard query groups by project and hour for last 48 hours
3. Hover details query returns individual log entries for specific filters
4. SQL queries use parameterized values (:script_name, :hour_start) where applicable
