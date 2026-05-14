"""Notification API endpoints."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user
from app.db.session import get_db
from app.schemas.notification import NotificationResponse
from app.services.notification_service import notification_service

router = APIRouter()


@router.get("/", response_model=List[NotificationResponse])
async def list_notifications(
    unread_only: bool = Query(False, description="Only show unread notifications"),
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """List all notifications for the current user."""
    return await notification_service.get_user_notifications(db, current_user, unread_only)


@router.put("/{notification_id}/read")
async def mark_as_read(
    notification_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Mark a notification as read."""
    success = await notification_service.mark_read(db, current_user, notification_id)
    if not success:
        raise HTTPException(status_code=404, detail="Notification not found")
    return {"message": "Notification marked as read"}


@router.put("/read-all")
async def mark_all_as_read(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Mark all notifications as read."""
    count = await notification_service.mark_all_read(db, current_user)
    return {"message": f"Marked {count} notifications as read", "count": count}
