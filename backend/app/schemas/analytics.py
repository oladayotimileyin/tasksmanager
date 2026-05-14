from datetime import datetime, date

from pydantic import BaseModel


class ProductivityAnalyticsResponse(BaseModel):
    id: str
    user_id: str
    date: date
    tasks_completed: int
    tasks_created: int
    focus_minutes: int
    productivity_score: float
    created_at: datetime

    class Config:
        from_attributes = True
