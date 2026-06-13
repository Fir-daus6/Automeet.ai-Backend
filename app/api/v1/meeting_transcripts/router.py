from fastapi import APIRouter
from .meeting_transcripts import  MeetingTranscriptRouter

meeting_transcripts_router = APIRouter()
meeting_transcripts_router.include_router(
    MeetingTranscriptRouter().router, tags=["Meeting Transcripts"]
)