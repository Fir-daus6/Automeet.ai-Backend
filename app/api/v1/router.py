from fastapi import APIRouter
from .users.router import user_router
from .auth.router import auth_router
from .team_roles.router import team_role_router 
from .meetings.router import meeting_router
from .meeting_transcripts.router import meeting_transcripts_router
from .meeting_notes.router import meeting_notes_router


router = APIRouter()
router.include_router(auth_router, prefix="/auth")
router.include_router(user_router, prefix="/users")
router.include_router(team_role_router, prefix="/team-roles")
router.include_router(meeting_router, prefix="/meetings")
router.include_router(meeting_transcripts_router, prefix="/meeting-transcripts")
router.include_router(meeting_notes_router, prefix="/meeting-notes")