from typing import List

from fastapi import APIRouter, HTTPException

from app.schemas.habit import HabitCreate, HabitUpdate, HabitResponse, HabitLogCreate, HabitLogResponse

router = APIRouter()


@router.get("/", response_model=List[HabitResponse])
async def list_habits():
    """List all habits for the current user."""
    return []


@router.post("/", response_model=HabitResponse)
async def create_habit(habit: HabitCreate):
    """Create a new habit."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/{habit_id}", response_model=HabitResponse)
async def get_habit(habit_id: str):
    """Get a specific habit by ID."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{habit_id}", response_model=HabitResponse)
async def update_habit(habit_id: str, habit: HabitUpdate):
    """Update a habit."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/{habit_id}")
async def delete_habit(habit_id: str):
    """Delete a habit."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/{habit_id}/log", response_model=HabitLogResponse)
async def log_habit(habit_id: str, log: HabitLogCreate):
    """Log a habit completion."""
    raise HTTPException(status_code=501, detail="Not implemented")
