"""Calendar API endpoints."""

from datetime import datetime, date
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user
from app.db.session import get_db
from app.schemas.calendar_event import CalendarEventCreate, CalendarEventUpdate, CalendarEventResponse
from app.services.calendar_service import calendar_service

router = APIRouter()


@router.get("/auth-url")
async def get_auth_url(
    current_user: str = Depends(get_current_user),
):
    """Get Google OAuth URL for calendar access."""
    url = await calendar_service.get_oauth_url(current_user)
    if not url:
        raise HTTPException(
            status_code=400,
            detail="Google Calendar OAuth not configured. Set GOOGLE_CLIENT_ID in environment.",
        )
    return {"auth_url": url}


@router.get("/callback")
async def google_calendar_callback(
    code: str,
    state: Optional[str] = None,
    current_user: str = Depends(get_current_user),
):
    """Handle Google Calendar OAuth callback."""
    user_id = state or current_user
    success = await calendar_service.handle_oauth_callback(code, user_id)
    if not success:
        raise HTTPException(status_code=400, detail="OAuth callback failed")
    return {"message": "Google Calendar connected successfully"}


@router.post("/sync")
async def sync_events(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Sync events from Google Calendar."""
    events = await calendar_service.sync_events(db, current_user)
    return {"message": "Calendar synced", "event_count": len(events)}


@router.get("/events", response_model=List[CalendarEventResponse])
async def list_events(
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """List all calendar events for the current user."""
    return await calendar_service.sync_events(db, current_user)


@router.post("/events", response_model=CalendarEventResponse, status_code=201)
async def create_event(
    event: CalendarEventCreate,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Create a new calendar event."""
    return await calendar_service.create_event(db, current_user, event)


@router.put("/events/{event_id}", response_model=CalendarEventResponse)
async def update_event(
    event_id: str,
    event: CalendarEventUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Update a calendar event."""
    updated = await calendar_service.update_event(db, current_user, event_id, event)
    if not updated:
        raise HTTPException(status_code=404, detail="Event not found")
    return updated


@router.delete("/events/{event_id}", status_code=204)
async def delete_event(
    event_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Delete a calendar event."""
    deleted = await calendar_service.delete_event(db, current_user, event_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Event not found")


@router.get("/conflicts")
async def check_conflicts(
    start_time: datetime = Query(..., description="Start time"),
    end_time: datetime = Query(..., description="End time"),
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Check for scheduling conflicts in a time range."""
    conflicts = await calendar_service.detect_conflicts(db, current_user, start_time, end_time)
    return {
        "has_conflicts": len(conflicts) > 0,
        "conflicts": [
            {
                "id": e.id,
                "title": e.title,
                "start_time": e.start_time.isoformat(),
                "end_time": e.end_time.isoformat(),
            }
            for e in conflicts
        ],
    }


@router.get("/free-slots")
async def get_free_slots(
    target_date: date = Query(..., description="Date to check for free slots"),
    db: AsyncSession = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    """Get free time slots for a given date."""
    slots = await calendar_service.get_free_slots(db, current_user, target_date)
    return {"date": target_date.isoformat(), "free_slots": slots}
