from fastapi import APIRouter, HTTPException

from app.schemas.ai_conversation import AIConversationCreate, AIConversationResponse

router = APIRouter()


@router.post("/chat")
async def chat(message: dict):
    """Send a message to the AI assistant."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.get("/conversations")
async def list_conversations():
    """List all AI conversations for the current user."""
    return []


@router.get("/conversations/{conversation_id}", response_model=AIConversationResponse)
async def get_conversation(conversation_id: str):
    """Get a specific AI conversation."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/suggest-tasks")
async def suggest_tasks():
    """Get AI-generated task suggestions."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/prioritize")
async def prioritize_tasks():
    """Get AI-powered task prioritization."""
    raise HTTPException(status_code=501, detail="Not implemented")
