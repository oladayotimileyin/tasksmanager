from typing import List

from fastapi import APIRouter, HTTPException

from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse

router = APIRouter()


@router.get("/", response_model=List[ProjectResponse])
async def list_projects():
    """List all projects for the current user."""
    return []


@router.post("/", response_model=ProjectResponse)
async def create_project(project: ProjectCreate):
    """Create a new project."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: str):
    """Get a specific project by ID."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(project_id: str, project: ProjectUpdate):
    """Update a project."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/{project_id}")
async def delete_project(project_id: str):
    """Delete a project."""
    raise HTTPException(status_code=501, detail="Not implemented")
