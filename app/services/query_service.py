from datetime import timedelta, datetime, timezone
from app import db
from app.models import LogEntry
from sqlalchemy import func


def get_dashboard_data(start_time=None, end_time=None):
    """Fetch logs from specified time range (defaulting to last 48 hours), grouped by project and hour.

    Returns vertical bar segments per hour for each project, showing:
    - Green segment: all runs succeeded
    - Red/Yellow segment: at least one failure in the hour

    Segments are ordered from oldest (left) to newest (right)."""
    if start_time is None:
        start_time = datetime.now(timezone.utc) - timedelta(hours=48)
    if end_time is None:
        end_time = datetime.now(timezone.utc)

    # Get all projects with any logs in the time range
    projects_query = db.session.query(LogEntry.script_name).filter(
        LogEntry.run_at >= start_time
    ).filter(
        LogEntry.run_at < end_time
    ).group_by(LogEntry.script_name).all()

    project_names = [p[0] for p in projects_query]

    result = []
    for script_name in project_names:
        # Find all hours where this project has logs (existing logs) + empty hours to fill gaps
        # hour_boundaries = db.session.query(
        #     func.date_trunc('hour', LogEntry.run_at).label('hour_start')
        # ).filter(
        #     LogEntry.script_name == script_name,
        #     LogEntry.run_at >= start_time
        # ).filter(
        #     LogEntry.run_at < end_time
        # ).group_by(func.date_trunc('hour', LogEntry.run_at)).all()

        # existing_hours = [row[0] for row in hour_boundaries]

        # Generate all hour boundaries including empty hours
        # if existing_hours:
        #     min_hour = min(existing_hours)
        #     max_hour = max(existing_hours)
        # else:
        #     min_hour = start_time
        #     max_hour = end_time

        min_hour = start_time
        max_hour = end_time

        current_hour = min_hour.replace(minute=0, second=0, microsecond=0)
        hour_segments = []

        while current_hour <= max_hour:
            hour_end = current_hour + timedelta(hours=1)

            # Check if this hour has any logs
            total_logs = db.session.query(LogEntry).filter(
                LogEntry.script_name == script_name,
                LogEntry.run_at >= current_hour,
                LogEntry.run_at < hour_end
            ).count()

            if total_logs > 0:
                success_count = db.session.query(LogEntry).filter(
                    LogEntry.script_name == script_name,
                    LogEntry.run_at >= current_hour,
                    LogEntry.run_at < hour_end,
                    LogEntry.succeeded == True
                ).count()

                failure_count = total_logs - success_count

                # Determine segment color: green if no failures, red if many failures, yellow if some
                has_failures = failure_count > 0
                # GitHub-style: green=good, red=bad, we'll use simple binary for now
                is_good = failure_count == 0
                is_warning = 0 < failure_count < total_logs
                is_failed = failure_count == total_logs

                hour_segments.append({
                    'hour_start': current_hour,
                    'total_logs': total_logs,
                    'success_count': success_count,
                    'failure_count': failure_count,
                    'is_good': is_good,
                    'is_warning': is_warning,
                    'is_failed': is_failed,
                    'is_na': False,
                    'tooltip_data': {
                        'hour_start': current_hour.strftime('%Y-%m-%d %H:%M'),
                        'total_runs': total_logs,
                        'succeeded': success_count,
                        'failed': failure_count,
                        'uptime_pct': round(success_count / total_logs * 100, 2) if total_logs > 0 else 100
                    }
                })
            else:
                # No logs in this hour - consider it a green "healthy" gap
                hour_segments.append({
                    'hour_start': current_hour,
                    'total_logs': 0,
                    'success_count': 0,
                    'failure_count': 0,
                    'is_good': False,
                    'is_warning': False,
                    'is_failed': False,
                    'is_na': True,
                    'tooltip_data': {
                        'hour_start': current_hour.strftime('%Y-%m-%d %H:%M'),
                        'total_runs': 0,
                        'succeeded': 0,
                        'failed': 0,
                        'uptime_pct': 0
                    }
                })

            current_hour += timedelta(hours=1)

        result.append({
            'script_name': script_name,
            'hour_segments': hour_segments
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
