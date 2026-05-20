from sqlalchemy import Column, Integer, String, Text
from app.core.database import Base


class LogEvent(Base):

    __tablename__ = "log_events"

    id = Column(Integer, primary_key=True, index=True)

    timestamp = Column(String)

    service = Column(String)

    severity = Column(String)

    message = Column(Text)

    trace_id = Column(String, nullable=True)