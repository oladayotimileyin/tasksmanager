from typing import List

from fastapi import APIRouter, HTTPException

from app.schemas.goal import GoalCreate, GoalUpdate, GoalResponse

router = APIRouter()


@router.get("/", response_model=List[GoalResponse])
async def list_goals():
    """List all goals for the current user."""
    return []


@router.post("/", response_model=GoalResponse)
async def create_goal(goal: GoalCreate):
    """Create a new goal."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/{goal_id}", response_model=GoalResponse)
async def get_goal(goal_id: str):
    """Get a specific goal by ID."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{goal_id}", response_model=GoalResponse)
async def update_goal(goal_id: str, goal: GoalUpdate):
    """Update a goal."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/{goal_id}")
async def delete_goal(goal_id: str):
    """Delete a goal."""
    raise HTTPException(status_code=501, detail="Not implemented")
