from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class GoalCreate(BaseModel):
    title: str
    description: Optional[str] = None
    target_date: Optional[datetime] = None
    category: Optional[str] = None


class GoalUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    target_date: Optional[datetime] = None
    progress: Optional[float] = None
    status: Optional[str] = None
    category: Optional[str] = None


class GoalResponse(BaseModel):
    id: str
    user_id: str
    title: str
    description: Optional[str] = None
    target_date: Optional[datetime] = None
    progress: float
    status: str
    category: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
