from typing import List

from fastapi import APIRouter, HTTPException

from app.schemas.analytics import ProductivityAnalyticsResponse

router = APIRouter()


@router.get("/", response_model=List[ProductivityAnalyticsResponse])
async def get_analytics():
    """Get productivity analytics for the current user."""
    return []


@router.get("/summary")
async def get_analytics_summary():
    """Get a summary of productivity metrics."""
    return {
        "total_tasks_completed": 0,
        "current_streak": 0,
        "average_productivity_score": 0.0,
        "total_focus_minutes": 0,
    }


@router.get("/trends")
async def get_trends():
    """Get productivity trends over time."""
    return []
