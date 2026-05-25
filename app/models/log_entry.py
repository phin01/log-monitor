from datetime import datetime
from app.config import db


class LogEntry(db.Model):
    __tablename__ = 'logging.script_runs'

    id = db.Column(db.Integer, primary_key=True)
    script_name = db.Column(db.String(255), nullable=False)
    run_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    succeeded = db.Column(db.Boolean, nullable=False, default=True)
    error_message = db.Column(db.Text, nullable=True)
