# backend/app/schemas.py
from pydantic import BaseModel
from typing import Optional


class MessageCreate(BaseModel):
session_id: str
role: str
content: str


class MessageOut(BaseModel):
id: int
session_id: str
role: str
content: str
created_at: Optional[str]


class QueryRequest(BaseModel):
session_id: str
message: str


class QueryResponse(BaseModel):
answer: str
confidence: float
escalate: bool
agent_note: Optional[str]