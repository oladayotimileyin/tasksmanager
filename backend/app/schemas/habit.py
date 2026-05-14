from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class HabitCreate(BaseModel):
    name: str
    description: Optional[str] = None
    frequency: str = "daily"
    color: str = "#10b981"


class HabitUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    frequency: Optional[str] = None
    color: Optional[str] = None


class HabitResponse(BaseModel):
    id: str
    user_id: str
    name: str
    description: Optional[str] = None
    frequency: str
    streak_current: int
    streak_best: int
    color: str
    created_at: datetime

    class Config:
        from_attributes = True


class HabitLogCreate(BaseModel):
    notes: Optional[str] = None


class HabitLogResponse(BaseModel):
    id: str
    habit_id: str
    logged_at: datetime
    notes: Optional[str] = None

    class Config:
        from_attributes = True
