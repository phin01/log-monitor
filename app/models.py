from . import db
from datetime import datetime, timezone

class LogEntry(db.Model):
    __tablename__ = 'script_runs'
    __table_args__ = {'schema': 'logging'}

    id = db.Column(db.Integer, primary_key=True)
    script_name = db.Column(db.String(255), nullable=False)
    run_at = db.Column(db.DateTime, nullable=False, default=datetime.now(timezone.utc))
    succeeded = db.Column(db.Boolean, nullable=False)
    error_message = db.Column(db.Text, nullable=True)
    