"""Tests for AI Service."""

import pytest
from unittest.mock import patch, MagicMock, AsyncMock

from app.services.ai_service import AIService


class TestAIServiceFallback:
    """Test AI service fallback behavior (no API key configured)."""

    def setup_method(self):
        """Set up test AI service without API key."""
        with patch("app.services.ai_service.settings") as mock_settings:
            mock_settings.GEMINI_API_KEY = None
            self.service = AIService()

    @pytest.mark.asyncio
    async def test_parse_task_from_text_basic(self):
        """Test basic task parsing from natural language."""
        result = await self.service.parse_task_from_text(
            "Remind me to follow up with John tomorrow"
        )
        assert result["title"] is not None
        assert result["priority"] == "medium"
        assert result["due_date"] is not None  # "tomorrow" detected

    @pytest.mark.asyncio
    async def test_parse_task_urgent_priority(self):
        """Test urgent priority detection."""
        result = await self.service.parse_task_from_text(
            "urgent: finish the report ASAP"
        )
        assert result["priority"] == "urgent"

    @pytest.mark.asyncio
    async def test_parse_task_category_detection(self):
        """Test category detection from keywords."""
        result = await self.service.parse_task_from_text(
            "Schedule a meeting with the client about the project"
        )
        assert result["category"] == "work"

    @pytest.mark.asyncio
    async def test_parse_task_health_category(self):
        """Test health category detection."""
        result = await self.service.parse_task_from_text(
            "Book a doctor appointment for next week"
        )
        assert result["category"] == "health"
        assert result["due_date"] is not None  # "next week" detected

    @pytest.mark.asyncio
    async def test_prioritize_tasks_empty(self):
        """Test prioritization with empty list."""
        result = await self.service.prioritize_tasks([])
        assert result == []

    @pytest.mark.asyncio
    async def test_prioritize_tasks_assigns_quadrants(self):
        """Test that prioritization assigns quadrants and scores."""
        tasks = [
            {"id": "1", "title": "Urgent task", "priority": "urgent", "due_date": None, "category": "work"},
            {"id": "2", "title": "Low task", "priority": "low", "due_date": None, "category": "personal"},
        ]
        result = await self.service.prioritize_tasks(tasks)
        assert len(result) == 2
        assert all("quadrant" in t for t in result)
        assert all("priority_score" in t for t in result)
        # Urgent should be first (highest score)
        assert result[0]["priority"] == "urgent"

    @pytest.mark.asyncio
    async def test_generate_daily_plan_fallback(self):
        """Test daily plan generation returns valid structure."""
        result = await self.service.generate_daily_plan([], [])
        assert "time_blocks" in result
        assert "focus_blocks" in result
        assert "breaks" in result
        assert "recommendations" in result
        assert len(result["time_blocks"]) > 0

    @pytest.mark.asyncio
    async def test_generate_weekly_plan_fallback(self):
        """Test weekly plan generation returns valid structure."""
        result = await self.service.generate_weekly_plan([], [], [], [])
        assert "days" in result
        assert "weekly_goals" in result
        assert "review_prompts" in result
        assert len(result["days"]) == 7

    @pytest.mark.asyncio
    async def test_get_productivity_recommendations(self):
        """Test recommendations returns list of strings."""
        result = await self.service.get_productivity_recommendations({})
        assert isinstance(result, list)
        assert len(result) > 0
        assert all(isinstance(r, str) for r in result)

    @pytest.mark.asyncio
    async def test_process_voice_command_create_task(self):
        """Test voice command for task creation."""
        result = await self.service.process_voice_command(
            "Add task: buy groceries for dinner"
        )
        assert result["intent"] == "create_task"
        assert "data" in result
        assert "response_text" in result

    @pytest.mark.asyncio
    async def test_process_voice_command_schedule(self):
        """Test voice command for scheduling."""
        result = await self.service.process_voice_command(
            "Schedule a meeting with the team at 3pm"
        )
        assert result["intent"] == "create_event"

    @pytest.mark.asyncio
    async def test_process_voice_command_plan(self):
        """Test voice command for planning."""
        result = await self.service.process_voice_command(
            "Plan my day"
        )
        assert result["intent"] == "plan"

    @pytest.mark.asyncio
    async def test_process_voice_command_query(self):
        """Test voice command defaults to query for unknown intents."""
        result = await self.service.process_voice_command(
            "What is the meaning of life?"
        )
        assert result["intent"] == "query"

    @pytest.mark.asyncio
    async def test_chat_fallback(self):
        """Test chat returns helpful fallback response."""
        result = await self.service.chat([
            {"role": "user", "content": "What can you help me with?"}
        ])
        assert isinstance(result, str)
        assert len(result) > 0

    @pytest.mark.asyncio
    async def test_chat_generic_response(self):
        """Test chat generic response."""
        result = await self.service.chat([
            {"role": "user", "content": "Hello"}
        ])
        assert isinstance(result, str)
        assert "productivity" in result.lower() or "task" in result.lower() or "assistant" in result.lower()
