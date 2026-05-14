"""Analytics Service - Productivity analytics aggregation."""

import uuid
from datetime import datetime, timedelta, date
from typing import Any, Dict, List, Optional

from sqlalchemy import select, and_, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.analytics import ProductivityAnalytics
from app.models.task import Task


class AnalyticsService:
    """Handles productivity analytics computation and storage."""

    async def get_daily_stats(
        self, db: AsyncSession, user_id: str, target_date: Optional[date] = None
    ) -> Dict[str, Any]:
        """Get daily productivity statistics."""
        if target_date is None:
            target_date = datetime.utcnow().date()

        result = await db.execute(
            select(ProductivityAnalytics).where(
                and_(
                    ProductivityAnalytics.user_id == user_id,
                    ProductivityAnalytics.date == target_date,
                )
            )
        )
        analytics = result.scalar_one_or_none()

        if analytics:
            return {
                "date": target_date.isoformat(),
                "tasks_completed": analytics.tasks_completed,
                "tasks_created": analytics.tasks_created,
                "focus_minutes": analytics.focus_minutes,
                "productivity_score": analytics.productivity_score,
            }

        # Calculate on the fly if no stored analytics
        day_start = datetime.combine(target_date, datetime.min.time())
        day_end = day_start + timedelta(days=1)

        # Count completed tasks
        completed_result = await db.execute(
            select(func.count(Task.id)).where(
                and_(
                    Task.user_id == user_id,
                    Task.status == "done",
                    Task.updated_at >= day_start,
                    Task.updated_at < day_end,
                )
            )
        )
        tasks_completed = completed_result.scalar() or 0

        # Count created tasks
        created_result = await db.execute(
            select(func.count(Task.id)).where(
                and_(
                    Task.user_id == user_id,
                    Task.created_at >= day_start,
                    Task.created_at < day_end,
                )
            )
        )
        tasks_created = created_result.scalar() or 0

        return {
            "date": target_date.isoformat(),
            "tasks_completed": tasks_completed,
            "tasks_created": tasks_created,
            "focus_minutes": 0,
            "productivity_score": min(tasks_completed * 10.0, 100.0),
        }

    async def get_weekly_summary(
        self, db: AsyncSession, user_id: str, week_start: Optional[date] = None
    ) -> Dict[str, Any]:
        """Get weekly productivity summary."""
        if week_start is None:
            today = datetime.utcnow().date()
            week_start = today - timedelta(days=today.weekday())

        week_end = week_start + timedelta(days=7)

        result = await db.execute(
            select(ProductivityAnalytics).where(
                and_(
                    ProductivityAnalytics.user_id == user_id,
                    ProductivityAnalytics.date >= week_start,
                    ProductivityAnalytics.date < week_end,
                )
            ).order_by(ProductivityAnalytics.date)
        )
        daily_records = list(result.scalars().all())

        total_completed = sum(r.tasks_completed for r in daily_records)
        total_created = sum(r.tasks_created for r in daily_records)
        total_focus = sum(r.focus_minutes for r in daily_records)
        avg_score = (
            sum(r.productivity_score for r in daily_records) / len(daily_records)
            if daily_records else 0.0
        )

        return {
            "week_start": week_start.isoformat(),
            "week_end": week_end.isoformat(),
            "total_tasks_completed": total_completed,
            "total_tasks_created": total_created,
            "total_focus_minutes": total_focus,
            "average_productivity_score": round(avg_score, 1),
            "daily_breakdown": [
                {
                    "date": r.date.isoformat(),
                    "tasks_completed": r.tasks_completed,
                    "productivity_score": r.productivity_score,
                }
                for r in daily_records
            ],
        }

    async def calculate_productivity_score(
        self, db: AsyncSession, user_id: str
    ) -> float:
        """Calculate current productivity score based on recent activity."""
        today = datetime.utcnow().date()
        week_ago = today - timedelta(days=7)

        result = await db.execute(
            select(ProductivityAnalytics).where(
                and_(
                    ProductivityAnalytics.user_id == user_id,
                    ProductivityAnalytics.date >= week_ago,
                )
            )
        )
        records = list(result.scalars().all())

        if not records:
            # Calculate from tasks
            week_start = datetime.combine(week_ago, datetime.min.time())
            completed_result = await db.execute(
                select(func.count(Task.id)).where(
                    and_(
                        Task.user_id == user_id,
                        Task.status == "done",
                        Task.updated_at >= week_start,
                    )
                )
            )
            completed = completed_result.scalar() or 0
            return min(completed * 5.0, 100.0)

        return round(
            sum(r.productivity_score for r in records) / len(records), 1
        )

    async def record_task_completion(self, db: AsyncSession, user_id: str) -> None:
        """Record a task completion in today's analytics."""
        today = datetime.utcnow().date()

        result = await db.execute(
            select(ProductivityAnalytics).where(
                and_(
                    ProductivityAnalytics.user_id == user_id,
                    ProductivityAnalytics.date == today,
                )
            )
        )
        analytics = result.scalar_one_or_none()

        if analytics:
            analytics.tasks_completed += 1
            analytics.productivity_score = min(analytics.tasks_completed * 10.0, 100.0)
        else:
            analytics = ProductivityAnalytics(
                id=str(uuid.uuid4()),
                user_id=user_id,
                date=today,
                tasks_completed=1,
                tasks_created=0,
                focus_minutes=0,
                productivity_score=10.0,
                created_at=datetime.utcnow(),
            )
            db.add(analytics)

        await db.commit()

    async def get_trends(
        self, db: AsyncSession, user_id: str, days: int = 30
    ) -> List[Dict[str, Any]]:
        """Get productivity trends over time."""
        end_date = datetime.utcnow().date()
        start_date = end_date - timedelta(days=days)

        result = await db.execute(
            select(ProductivityAnalytics).where(
                and_(
                    ProductivityAnalytics.user_id == user_id,
                    ProductivityAnalytics.date >= start_date,
                )
            ).order_by(ProductivityAnalytics.date)
        )
        records = list(result.scalars().all())

        return [
            {
                "date": r.date.isoformat(),
                "tasks_completed": r.tasks_completed,
                "tasks_created": r.tasks_created,
                "focus_minutes": r.focus_minutes,
                "productivity_score": r.productivity_score,
            }
            for r in records
        ]


# Singleton instance
analytics_service = AnalyticsService()
