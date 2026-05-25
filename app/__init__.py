import os
from flask import Flask, render_template
from dotenv import load_dotenv
from sqlalchemy import create_engine
from app.models.init_db import init_db
from app.services.query_service import get_logs_by_project_hour

load_dotenv()


def create_app(config=None):
    app = Flask(__name__)

    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        raise ValueError("DATABASE_URL environment variable is required")

    engine = create_engine(db_url)
    init_db(engine)

@app.route("/dashboard")
def dashboard():
    logs = get_logs_by_project_hour(app.db_session, hours=48)
    return render_template("dashboard.html", logs=logs)


@app.route("/api/logs")
def api_logs():
    from flask import request, jsonify
    project_name = request.args.get("project")
    date_str = request.args.get("date")
    if not project_name or not date_str:
        return jsonify({"error": "Missing parameters"}), 400
    logs = get_logs_for_hover(app.db_session, project_name, date_str)
    return jsonify(logs)

app.db_session = engine  # Hacky but works for this simple setup
return app
