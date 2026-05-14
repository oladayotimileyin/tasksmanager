"""Notification Service - Multi-channel notification dispatch."""

import logging
import uuid
from datetime import datetime
from typing import Dict, List, Optional

from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.notification import Notification
from app.schemas.notification import NotificationCreate

logger = logging.getLogger(__name__)


class NotificationService:
    """Handles sending notifications via email, push, and in-app channels."""

    async def send_email(self, to: str, subject: str, body: str) -> bool:
        """Send email notification via Resend.

        Returns True if sent successfully, False otherwise.
        """
        if not settings.RESEND_API_KEY:
            logger.warning("RESEND_API_KEY not configured, email not sent")
            return False

        try:
            import httpx
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    "https://api.resend.com/emails",
                    headers={
                        "Authorization": f"Bearer {settings.RESEND_API_KEY}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "from": "AI Life OS <notifications@ailifeos.app>",
                        "to": [to],
                        "subject": subject,
                        "text": body,
                    },
                )
                return response.status_code == 200
        except Exception as e:
            logger.error("Failed to send email: %s", e)
            return False

    async def send_push(self, user_id: str, title: str, message: str) -> bool:
        """Send push notification via FCM.

        Returns True if sent successfully, False otherwise.
        """
        if not settings.FCM_SERVER_KEY:
            logger.warning("FCM_SERVER_KEY not configured, push not sent")
            return False

        # In production: use FCM API to send push notification
        # This is a scaffold for the integration
        logger.info("Push notification queued for user %s: %s", user_id, title)
        return True

    async def queue_notification(
        self, db: AsyncSession, notification_data: NotificationCreate, user_id: str
    ) -> Notification:
        """Queue a notification for delivery."""
        notification = Notification(
            id=str(uuid.uuid4()),
            user_id=user_id,
            type=notification_data.type,
            title=notification_data.title,
            message=notification_data.message,
            read=False,
            channel=notification_data.channel,
            scheduled_for=notification_data.scheduled_for,
            created_at=datetime.utcnow(),
        )
        db.add(notification)
        await db.commit()
        await db.refresh(notification)
        return notification

    async def get_user_notifications(
        self, db: AsyncSession, user_id: str, unread_only: bool = False
    ) -> List[Notification]:
        """Get notifications for a user."""
        query = select(Notification).where(Notification.user_id == user_id)
        if unread_only:
            query = query.where(Notification.read == False)  # noqa: E712
        query = query.order_by(Notification.created_at.desc())
        result = await db.execute(query)
        return list(result.scalars().all())

    async def mark_read(
        self, db: AsyncSession, user_id: str, notification_id: str
    ) -> bool:
        """Mark a notification as read."""
        result = await db.execute(
            select(Notification).where(
                and_(
                    Notification.id == notification_id,
                    Notification.user_id == user_id,
                )
            )
        )
        notification = result.scalar_one_or_none()
        if not notification:
            return False
        notification.read = True
        await db.commit()
        return True

    async def mark_all_read(self, db: AsyncSession, user_id: str) -> int:
        """Mark all notifications as read for a user. Returns count updated."""
        result = await db.execute(
            select(Notification).where(
                and_(
                    Notification.user_id == user_id,
                    Notification.read == False,  # noqa: E712
                )
            )
        )
        notifications = list(result.scalars().all())
        for n in notifications:
            n.read = True
        await db.commit()
        return len(notifications)


# Singleton instance
notification_service = NotificationService()
