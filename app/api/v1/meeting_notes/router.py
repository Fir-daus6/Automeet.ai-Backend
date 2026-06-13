from fastapi import APIRouter
from .meeting_notes import MeetingNotesRouter

meeting_notes_router = APIRouter()
meeting_notes_router.include_router(
    MeetingNotesRouter().router, tags=["Meeting Notes"]
)