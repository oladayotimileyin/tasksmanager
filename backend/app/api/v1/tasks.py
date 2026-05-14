from typing import List

from fastapi import APIRouter, HTTPException

from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse

router = APIRouter()


@router.get("/", response_model=List[TaskResponse])
async def list_tasks():
    """List all tasks for the current user."""
    return []


@router.post("/", response_model=TaskResponse)
async def create_task(task: TaskCreate):
    """Create a new task."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: str):
    """Get a specific task by ID."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: str, task: TaskUpdate):
    """Update a task."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/{task_id}")
async def delete_task(task_id: str):
    """Delete a task."""
    raise HTTPException(status_code=501, detail="Not implemented")
