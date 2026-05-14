"""Task API endpoints."""

from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user
from app.db.session import get_db
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.services.task_service import task_service

router = APIRouter()


@router.get("/", response_model=List[TaskResponse])
async def list_tasks(
    status: Optional[str] = Query(None, description="Filter by status"),
    priority: Optional[str] = Query(None, description="Filter by priority"),
    project_id: Optional[str] = Query(None, description="Filter by project"),
    category: Optional[str] = Query(None, description="Filter by category"),
    due_date_from: Optional[datetime] = Query(None, description="Due date from"),
    due_date_to: Optional[datetime] = Query(None, description="Due date to"),
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """List all tasks for the current user with optional filters."""
    filters = {}
    if status:
        filters["status"] = status
    if priority:
        filters["priority"] = priority
    if project_id:
        filters["project_id"] = project_id
    if category:
        filters["category"] = category
    if due_date_from:
        filters["due_date_from"] = due_date_from
    if due_date_to:
        filters["due_date_to"] = due_date_to

    return await task_service.get_tasks(db, current_user, filters if filters else None)


@router.post("/", response_model=TaskResponse, status_code=201)
async def create_task(
    task: TaskCreate,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Create a new task from structured input."""
    return await task_service.create_task(db, current_user, task)


@router.post("/ai", response_model=TaskResponse, status_code=201)
async def create_task_from_ai(
    body: dict,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Create a task from natural language input using AI parsing."""
    text = body.get("text", "")
    if not text:
        raise HTTPException(status_code=400, detail="'text' field is required")
    return await task_service.create_task_from_ai(db, current_user, text)


@router.get("/today", response_model=List[TaskResponse])
async def get_today_tasks(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get tasks due today."""
    return await task_service.get_today_tasks(db, current_user)


@router.post("/prioritize")
async def prioritize_tasks(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Run AI prioritization on all pending tasks."""
    tasks = await task_service.auto_prioritize(db, current_user)
    return {"message": "Tasks prioritized", "count": len(tasks)}


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get a specific task by ID."""
    task = await task_service.get_task(db, current_user, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: str,
    task: TaskUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Update a task."""
    updated = await task_service.update_task(db, current_user, task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated


@router.delete("/{task_id}", status_code=204)
async def delete_task(
    task_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Delete a task."""
    deleted = await task_service.delete_task(db, current_user, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
