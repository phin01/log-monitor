from sqlalchemy import create_engine
from app.models.log_entry import Base


def init_db(engine):
    """Initialize database tables."""
    Base.metadata.create_all(engine)
