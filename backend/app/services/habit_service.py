"""Habit Service - Habit tracking with streak calculation and AI routine suggestions."""

import uuid
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from sqlalchemy import select, and_, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.habit import Habit, HabitLog
from app.schemas.habit import HabitCreate, HabitUpdate
from app.services.ai_service import ai_service


class HabitService:
    """Handles habit CRUD, logging, streak tracking, and routine suggestions."""

    async def create_habit(
        self, db: AsyncSession, user_id: str, habit_data: HabitCreate
    ) -> Habit:
        """Create a new habit."""
        habit = Habit(
            id=str(uuid.uuid4()),
            user_id=user_id,
            name=habit_data.name,
            description=habit_data.description,
            frequency=habit_data.frequency,
            color=habit_data.color,
            streak_current=0,
            streak_best=0,
            created_at=datetime.utcnow(),
        )
        db.add(habit)
        await db.commit()
        await db.refresh(habit)
        return habit

    async def log_habit(
        self, db: AsyncSession, user_id: str, habit_id: str, notes: Optional[str] = None
    ) -> Optional[HabitLog]:
        """Log a habit completion and update streak."""
        result = await db.execute(
            select(Habit).where(and_(Habit.id == habit_id, Habit.user_id == user_id))
        )
        habit = result.scalar_one_or_none()
        if not habit:
            return None

        log = HabitLog(
            id=str(uuid.uuid4()),
            habit_id=habit_id,
            logged_at=datetime.utcnow(),
            notes=notes,
        )
        db.add(log)

        # Flush to ensure the new log is visible in the streak query
        await db.flush()

        # Update streak
        await self.update_streak(db, habit)
        await db.commit()
        await db.refresh(log)
        return log

    async def get_habits(self, db: AsyncSession, user_id: str) -> List[Habit]:
        """Get all habits for a user."""
        result = await db.execute(
            select(Habit).where(Habit.user_id == user_id).order_by(Habit.created_at.desc())
        )
        return list(result.scalars().all())

    async def get_habit(
        self, db: AsyncSession, user_id: str, habit_id: str
    ) -> Optional[Habit]:
        """Get a single habit."""
        result = await db.execute(
            select(Habit).where(and_(Habit.id == habit_id, Habit.user_id == user_id))
        )
        return result.scalar_one_or_none()

    async def update_habit(
        self, db: AsyncSession, user_id: str, habit_id: str, habit_data: HabitUpdate
    ) -> Optional[Habit]:
        """Update a habit."""
        habit = await self.get_habit(db, user_id, habit_id)
        if not habit:
            return None

        update_dict = habit_data.model_dump(exclude_unset=True)
        for field, value in update_dict.items():
            setattr(habit, field, value)

        await db.commit()
        await db.refresh(habit)
        return habit

    async def delete_habit(self, db: AsyncSession, user_id: str, habit_id: str) -> bool:
        """Delete a habit."""
        habit = await self.get_habit(db, user_id, habit_id)
        if not habit:
            return False
        await db.delete(habit)
        await db.commit()
        return True

    async def get_streaks(self, db: AsyncSession, user_id: str) -> Dict[str, Dict[str, int]]:
        """Get streak information for all habits.

        Returns: {habit_id: {current: n, best: n}}
        """
        habits = await self.get_habits(db, user_id)
        streaks: Dict[str, Dict[str, int]] = {}
        for habit in habits:
            streaks[habit.id] = {
                "current": habit.streak_current,
                "best": habit.streak_best,
            }
        return streaks

    async def update_streak(self, db: AsyncSession, habit: Habit) -> Habit:
        """Update streak for a habit based on recent logs."""
        # Get the last two logs to determine if streak continues
        result = await db.execute(
            select(HabitLog)
            .where(HabitLog.habit_id == habit.id)
            .order_by(HabitLog.logged_at.desc())
            .limit(2)
        )
        logs = list(result.scalars().all())

        if len(logs) == 0:
            habit.streak_current = 1
        elif len(logs) == 1:
            habit.streak_current = habit.streak_current + 1
        else:
            # Check if the last log was within the frequency window
            last_log = logs[1]  # second most recent (before the current one)
            time_diff = datetime.utcnow() - last_log.logged_at

            if habit.frequency == "daily" and time_diff <= timedelta(days=2):
                habit.streak_current += 1
            elif habit.frequency == "weekly" and time_diff <= timedelta(days=8):
                habit.streak_current += 1
            else:
                habit.streak_current = 1

        # Update best streak
        if habit.streak_current > habit.streak_best:
            habit.streak_best = habit.streak_current

        return habit

    async def suggest_routines(
        self, db: AsyncSession, user_id: str
    ) -> List[Dict[str, Any]]:
        """Suggest routines based on user habits and patterns."""
        habits = await self.get_habits(db, user_id)

        if not habits:
            return [
                {
                    "name": "Morning Routine",
                    "habits": ["Meditation", "Exercise", "Journaling"],
                    "time": "07:00",
                    "duration_minutes": 60,
                },
                {
                    "name": "Evening Routine",
                    "habits": ["Reading", "Reflection", "Plan Tomorrow"],
                    "time": "21:00",
                    "duration_minutes": 45,
                },
            ]

        habit_names = [h.name for h in habits]
        return [
            {
                "name": "Daily Routine",
                "habits": habit_names[:5],
                "time": "08:00",
                "duration_minutes": 30 * len(habit_names[:5]),
            },
        ]


# Singleton instance
habit_service = HabitService()
