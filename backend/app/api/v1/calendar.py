from typing import List

from fastapi import APIRouter, HTTPException

from app.schemas.calendar_event import CalendarEventCreate, CalendarEventUpdate, CalendarEventResponse

router = APIRouter()


@router.get("/events", response_model=List[CalendarEventResponse])
async def list_events():
    """List all calendar events for the current user."""
    return []


@router.post("/events", response_model=CalendarEventResponse)
async def create_event(event: CalendarEventCreate):
    """Create a new calendar event."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.put("/events/{event_id}", response_model=CalendarEventResponse)
async def update_event(event_id: str, event: CalendarEventUpdate):
    """Update a calendar event."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/events/{event_id}")
async def delete_event(event_id: str):
    """Delete a calendar event."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/sync")
async def sync_google_calendar():
    """Sync events with Google Calendar."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/callback")
async def google_calendar_callback(code: str):
    """Handle Google Calendar OAuth callback."""
    raise HTTPException(status_code=501, detail="Not implemented")
