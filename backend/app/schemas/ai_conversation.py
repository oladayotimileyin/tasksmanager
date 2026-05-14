from datetime import datetime
from typing import Optional, Any

from pydantic import BaseModel


class AIConversationCreate(BaseModel):
    messages: list = []
    context: Optional[str] = None


class AIConversationResponse(BaseModel):
    id: str
    user_id: str
    messages: Any
    context: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
