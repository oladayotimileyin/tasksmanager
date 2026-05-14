"""Calendar Service - Google Calendar integration with OAuth flow."""

import uuid
from datetime import datetime, timedelta, date
from typing import Any, Dict, List, Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.calendar_event import CalendarEvent
from app.schemas.calendar_event import CalendarEventCreate, CalendarEventUpdate


class CalendarService:
    """Handles Google Calendar integration and event management."""

    async def get_oauth_url(self, user_id: str) -> str:
        """Generate Google OAuth URL for calendar access."""
        if not settings.GOOGLE_CLIENT_ID:
            return ""

        scopes = "https://www.googleapis.com/auth/calendar.readonly https://www.googleapis.com/auth/calendar.events"
        oauth_url = (
            "https://accounts.google.com/o/oauth2/v2/auth?"
            f"client_id={settings.GOOGLE_CLIENT_ID}&"
            f"redirect_uri={settings.GOOGLE_REDIRECT_URI}&"
            "response_type=code&"
            f"scope={scopes}&"
            "access_type=offline&"
            f"state={user_id}"
        )
        return oauth_url

    async def handle_oauth_callback(self, code: str, user_id: str) -> bool:
        """Handle Google OAuth callback and store tokens.

        In production, this would exchange the code for tokens and store them.
        """
        if not settings.GOOGLE_CLIENT_ID or not settings.GOOGLE_CLIENT_SECRET:
            return False

        # In production: exchange code for access/refresh tokens using httpx
        # For now, return success scaffold
        return True

    async def sync_events(self, db: AsyncSession, user_id: str) -> List[CalendarEvent]:
        """Sync events from Google Calendar.

        In production, this would fetch events from the Google Calendar API.
        Returns locally stored events for now.
        """
        result = await db.execute(
            select(CalendarEvent).where(CalendarEvent.user_id == user_id)
            .order_by(CalendarEvent.start_time)
        )
        return list(result.scalars().all())

    async def create_event(
        self, db: AsyncSession, user_id: str, event_data: CalendarEventCreate
    ) -> CalendarEvent:
        """Create a new calendar event."""
        event = CalendarEvent(
            id=str(uuid.uuid4()),
            user_id=user_id,
            title=event_data.title,
            description=event_data.description,
            start_time=event_data.start_time,
            end_time=event_data.end_time,
            recurrence_rule=event_data.recurrence_rule,
            is_synced=False,
            created_at=datetime.utcnow(),
        )
        db.add(event)
        await db.commit()
        await db.refresh(event)
        return event

    async def update_event(
        self, db: AsyncSession, user_id: str, event_id: str, event_data: CalendarEventUpdate
    ) -> Optional[CalendarEvent]:
        """Update a calendar event."""
        result = await db.execute(
            select(CalendarEvent).where(
                and_(CalendarEvent.id == event_id, CalendarEvent.user_id == user_id)
            )
        )
        event = result.scalar_one_or_none()
        if not event:
            return None

        update_dict = event_data.model_dump(exclude_unset=True)
        for field, value in update_dict.items():
            setattr(event, field, value)

        await db.commit()
        await db.refresh(event)
        return event

    async def delete_event(self, db: AsyncSession, user_id: str, event_id: str) -> bool:
        """Delete a calendar event."""
        result = await db.execute(
            select(CalendarEvent).where(
                and_(CalendarEvent.id == event_id, CalendarEvent.user_id == user_id)
            )
        )
        event = result.scalar_one_or_none()
        if not event:
            return False
        await db.delete(event)
        await db.commit()
        return True

    async def detect_conflicts(
        self, db: AsyncSession, user_id: str, start_time: datetime, end_time: datetime
    ) -> List[CalendarEvent]:
        """Detect scheduling conflicts for a given time range."""
        result = await db.execute(
            select(CalendarEvent).where(
                and_(
                    CalendarEvent.user_id == user_id,
                    CalendarEvent.start_time < end_time,
                    CalendarEvent.end_time > start_time,
                )
            ).order_by(CalendarEvent.start_time)
        )
        return list(result.scalars().all())

    async def get_free_slots(
        self, db: AsyncSession, user_id: str, target_date: date
    ) -> List[Dict[str, Any]]:
        """Get free time slots for a given date.

        Assumes working hours 09:00-17:00.
        """
        day_start = datetime.combine(target_date, datetime.min.time()).replace(hour=9)
        day_end = datetime.combine(target_date, datetime.min.time()).replace(hour=17)

        result = await db.execute(
            select(CalendarEvent).where(
                and_(
                    CalendarEvent.user_id == user_id,
                    CalendarEvent.start_time >= day_start,
                    CalendarEvent.end_time <= day_end,
                )
            ).order_by(CalendarEvent.start_time)
        )
        events = list(result.scalars().all())

        free_slots: List[Dict[str, Any]] = []
        current_time = day_start

        for event in events:
            if event.start_time > current_time:
                free_slots.append({
                    "start": current_time.isoformat(),
                    "end": event.start_time.isoformat(),
                    "duration_minutes": int((event.start_time - current_time).total_seconds() / 60),
                })
            current_time = max(current_time, event.end_time)

        if current_time < day_end:
            free_slots.append({
                "start": current_time.isoformat(),
                "end": day_end.isoformat(),
                "duration_minutes": int((day_end - current_time).total_seconds() / 60),
            })

        return free_slots


# Singleton instance
calendar_service = CalendarService()
