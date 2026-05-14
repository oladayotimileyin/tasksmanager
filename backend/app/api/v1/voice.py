"""Voice API endpoints."""

from fastapi import APIRouter, Depends, HTTPException

from app.core.security import get_current_user
from app.services.ai_service import ai_service

router = APIRouter()


@router.post("/process")
async def process_voice(
    body: dict,
    current_user: str = Depends(get_current_user),
):
    """Process a voice command transcript and determine intent."""
    transcript = body.get("transcript", "")
    if not transcript:
        raise HTTPException(status_code=400, detail="'transcript' field is required")
    result = await ai_service.process_voice_command(transcript)
    return result
