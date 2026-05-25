from datetime import timedelta, datetime
from app import db
from app.models import LogEntry
from sqlalchemy import func

def get_dashboard_data():
    """Fetch logs from last 48 hours, grouped by project and hour."""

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

    result = []
    for row in logs:
        success_count = db.session.query(LogEntry).filter(
            LogEntry.script_name == row[0],
            LogEntry.run_at >= row[1],
            LogEntry.run_at < row[1] + timedelta(hours=1),
            LogEntry.succeeded == True
        ).count()

        failure_count = row[2] - success_count

        # Calculate failure ratio for status bar coloring
        if row[2] > 0:
            failure_ratio = failure_count / row[2]
        else:
            failure_ratio = 0.0

        result.append({
            'script_name': row[0],
            'hour_start': row[1],
            'total_logs': row[2],
            'success_count': success_count,
            'failure_count': failure_count,
            'failure_ratio': failure_ratio
        })

    return sorted(result, key=lambda x: x['script_name'])


def get_hover_details(project_name, hour_start):
    """Fetch individual log entries for a specific project and hour."""
    logs = db.session.query(LogEntry).filter(
        LogEntry.script_name == project_name,
        LogEntry.run_at >= hour_start,
        LogEntry.run_at < hour_start + timedelta(hours=1)
    ).all()

    return [{
        'run_at': log.run_at,
        'succeeded': log.succeeded,
        'error_message': log.error_message
    } for log in logs]
