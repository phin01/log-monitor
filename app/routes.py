from flask import current_app as app, render_template, jsonify, request
from . import db
from .models import LogEntry
from app.services.query_service import get_dashboard_data, get_hover_details

@app.route("/dashboard")
def dashboard():
    runs = get_dashboard_data()
    return render_template("dashboard.html", logs=runs)


# NOTE: not currently used. The dashboard inlines per-hour run details into
# the page payload (see get_dashboard_data's 'runs' key) and JS renders the
# tooltip client-side. Kept for a potential future lazy-load refactor.
@app.route("/dashboard/hover")
def hover():
    project_name = request.args.get('project')
    hour_start_str = request.args.get('hour')

    if not project_name or not hour_start_str:
        return jsonify([])

    from datetime import datetime, timezone
    hour_start = datetime.strptime(hour_start_str, '%Y-%m-%d').replace(tzinfo=timezone.utc)

    details = get_hover_details(project_name, hour_start)
    return jsonify(details)