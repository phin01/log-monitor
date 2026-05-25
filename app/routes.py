from flask import current_app as app, render_template
from . import db
from .models import LogEntry
from app.services.query_service import get_dashboard_data, get_hover_details

@app.route("/dashboard")
def dashboard():
    # runs = LogEntry.query.order_by(LogEntry.run_at.desc()).all()
    runs = get_dashboard_data()
    return render_template("dashboard.html", logs=runs)