"""Analytics API endpoints."""

from datetime import date
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user
from app.db.session import get_db
from app.services.analytics_service import analytics_service

router = APIRouter()


@router.get("/daily")
async def get_daily_stats(
    target_date: Optional[date] = Query(None, description="Date for stats (default: today)"),
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get daily productivity statistics."""
    return await analytics_service.get_daily_stats(db, current_user, target_date)


@router.get("/weekly")
async def get_weekly_summary(
    week_start: Optional[date] = Query(None, description="Week start date (default: current week)"),
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get weekly productivity summary."""
    return await analytics_service.get_weekly_summary(db, current_user, week_start)


@router.get("/score")
async def get_productivity_score(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get current productivity score."""
    score = await analytics_service.calculate_productivity_score(db, current_user)
    return {"productivity_score": score}


@router.get("/trends")
async def get_trends(
    days: int = Query(30, description="Number of days for trend data"),
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get productivity trends over time."""
    return await analytics_service.get_trends(db, current_user, days)
