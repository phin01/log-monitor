from sqlalchemy import text, func
from app.models.log_entry import LogEntry


def get_logs_by_project_hour(db_session, hours=48):
    """Get logs grouped by project and hour for the last N hours."""
    query = text("""
        SELECT
            project_name,
            DATE(timestamp) as log_date,
            EXTRACT(HOUR FROM timestamp) as hour_of_day,
            COUNT(*) as total_logs,
            SUM(CASE WHEN success THEN 1 ELSE 0 END) as success_count,
            SUM(CASE WHEN NOT success THEN 1 ELSE 0 END) as failure_count
        FROM LogEntry
        WHERE timestamp >= NOW() - INTERVAL :hours HOUR
          AND timestamp <= NOW()
        GROUP BY project_name, DATE(timestamp), EXTRACT(HOUR FROM timestamp)
        ORDER BY project_name, log_date DESC, hour_of_day ASC
    """)

    results = db_session.execute(query, {"hours": hours}).fetchall()
    return [dict(row) for row in results]


def get_logs_for_hover(db_session, project_name, date_str):
    """Get individual log entries for a specific project and date (for hover details)."""
    query = text("""
        SELECT
            id,
            timestamp,
            success,
            error_message
        FROM LogEntry
        WHERE project_name = :project_name
          AND DATE(timestamp) = :date_str
        ORDER BY timestamp ASC
    """)

    results = db_session.execute(query, {"project_name": project_name, "date_str": date_str}).fetchall()
    return [dict(row) for row in results]
