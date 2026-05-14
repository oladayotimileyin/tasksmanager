from typing import List

from fastapi import APIRouter, HTTPException

from app.schemas.notification import NotificationCreate, NotificationResponse

router = APIRouter()


@router.get("/", response_model=List[NotificationResponse])
async def list_notifications():
    """List all notifications for the current user."""
    return []


@router.post("/", response_model=NotificationResponse)
async def create_notification(notification: NotificationCreate):
    """Create a new notification."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/{notification_id}/read")
async def mark_as_read(notification_id: str):
    """Mark a notification as read."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/read-all")
async def mark_all_as_read():
    """Mark all notifications as read."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/{notification_id}")
async def delete_notification(notification_id: str):
    """Delete a notification."""
    raise HTTPException(status_code=501, detail="Not implemented")
