from typing import Optional
from pydantic import BaseModel


class ChatRequest(BaseModel):
    user_message: str
    thread_id: Optional[str] = None


class ChatResponse(BaseModel):
    reply: str
    trace_id: str
    model: str
