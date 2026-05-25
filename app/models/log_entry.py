from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class LogEntry(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True)
    project_name = Column(String(255), nullable=False)
    timestamp = Column(DateTime, nullable=False)
    success = Column(Boolean, nullable=False)
    error_message = Column(Text)
