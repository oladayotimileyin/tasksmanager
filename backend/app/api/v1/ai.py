"""AI API endpoints."""

from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user
from app.db.session import get_db
from app.services.ai_service import ai_service
from app.services.analytics_service import analytics_service
from app.services.planner_service import planner_service

router = APIRouter()


@router.post("/parse")
async def parse_natural_language(
    body: dict,
    current_user: str = Depends(get_current_user),
):
    """Parse natural language text into structured task data."""
    text = body.get("text", "")
    if not text:
        raise HTTPException(status_code=400, detail="'text' field is required")
    result = await ai_service.parse_task_from_text(text)
    return result


@router.post("/chat")
async def chat(
    body: dict,
    current_user: str = Depends(get_current_user),
):
    """Conversational AI assistant."""
    messages = body.get("messages", [])
    context = body.get("context")
    if not messages:
        raise HTTPException(status_code=400, detail="'messages' field is required")
    response = await ai_service.chat(messages, context)
    return {"response": response}


@router.get("/recommendations")
async def get_recommendations(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get AI-powered productivity recommendations."""
    stats = await analytics_service.get_daily_stats(db, current_user)
    recommendations = await ai_service.get_productivity_recommendations(stats)
    return {"recommendations": recommendations}


@router.post("/daily-plan")
async def generate_daily_plan(
    body: Optional[dict] = None,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Generate an AI-optimized daily plan."""
    plan = await planner_service.generate_daily_plan(db, current_user)
    return plan


@router.post("/weekly-plan")
async def generate_weekly_plan(
    body: Optional[dict] = None,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Generate an AI-optimized weekly plan."""
    plan = await planner_service.generate_weekly_plan(db, current_user)
    return plan
