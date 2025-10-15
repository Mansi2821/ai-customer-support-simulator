# backend/app/models.py
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, Boolean, ForeignKey
from sqlalchemy.sql import func
from .db import Base


class Session(Base):
__tablename__ = "sessions"
id = Column(String, primary_key=True)
created_at = Column(DateTime(timezone=True), server_default=func.now())
metadata = Column(JSON, nullable=True)


class Message(Base):
__tablename__ = "messages"
id = Column(Integer, primary_key=True, autoincrement=True)
session_id = Column(String, ForeignKey("sessions.id"), index=True)
role = Column(String)
content = Column(Text)
created_at = Column(DateTime(timezone=True), server_default=func.now())


class Escalation(Base):
__tablename__ = "escalations"
id = Column(Integer, primary_key=True, autoincrement=True)
session_id = Column(String, ForeignKey("sessions.id"), index=True)
reason = Column(Text)
resolved = Column(Boolean, default=False)
created_at = Column(DateTime(timezone=True), server_default=func.now())