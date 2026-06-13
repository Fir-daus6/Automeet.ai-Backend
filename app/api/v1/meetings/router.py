from fastapi import APIRouter
from .meetings import MeetingRouter

meeting_router = APIRouter()
meeting_router.include_router(
    MeetingRouter().router, prefix="/meetings", tags=["Meetings"]
)