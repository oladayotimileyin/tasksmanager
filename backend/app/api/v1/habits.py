"""Habit API endpoints."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user
from app.db.session import get_db
from app.schemas.habit import HabitCreate, HabitUpdate, HabitResponse, HabitLogCreate, HabitLogResponse
from app.services.habit_service import habit_service

router = APIRouter()


@router.get("/", response_model=List[HabitResponse])
async def list_habits(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """List all habits for the current user."""
    return await habit_service.get_habits(db, current_user)


@router.post("/", response_model=HabitResponse, status_code=201)
async def create_habit(
    habit: HabitCreate,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Create a new habit."""
    return await habit_service.create_habit(db, current_user, habit)


@router.get("/streaks")
async def get_streaks(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get streak information for all habits."""
    return await habit_service.get_streaks(db, current_user)


@router.get("/routines")
async def suggest_routines(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get AI-suggested routines."""
    return await habit_service.suggest_routines(db, current_user)


@router.get("/{habit_id}", response_model=HabitResponse)
async def get_habit(
    habit_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get a specific habit by ID."""
    habit = await habit_service.get_habit(db, current_user, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit


@router.put("/{habit_id}", response_model=HabitResponse)
async def update_habit(
    habit_id: str,
    habit: HabitUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Update a habit."""
    updated = await habit_service.update_habit(db, current_user, habit_id, habit)
    if not updated:
        raise HTTPException(status_code=404, detail="Habit not found")
    return updated


@router.delete("/{habit_id}", status_code=204)
async def delete_habit(
    habit_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Delete a habit."""
    deleted = await habit_service.delete_habit(db, current_user, habit_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Habit not found")


@router.post("/{habit_id}/log", response_model=HabitLogResponse, status_code=201)
async def log_habit(
    habit_id: str,
    log: HabitLogCreate,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Log a habit completion."""
    habit_log = await habit_service.log_habit(db, current_user, habit_id, log.notes)
    if not habit_log:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit_log
