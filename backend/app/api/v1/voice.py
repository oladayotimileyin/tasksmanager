from fastapi import APIRouter, HTTPException, UploadFile, File

router = APIRouter()


@router.post("/transcribe")
async def transcribe_voice(file: UploadFile = File(...)):
    """Transcribe voice input to text."""
    raise HTTPException(status_code=501, detail="Not implemented")


@router.post("/command")
async def voice_command(command: dict):
    """Process a voice command."""
    raise HTTPException(status_code=501, detail="Not implemented")
