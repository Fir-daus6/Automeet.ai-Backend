from app.models.meeting_notes import MeetingNotes
from app.crud.activity_base import ActivityCRUDBase
from app.schemas.meeting_notes import (
    MeetingNotesCreateSchema,
    MeetingNotesUpdateSchema,
    
)


class CRUDMeetingNote(ActivityCRUDBase[MeetingNotes, MeetingNotesCreateSchema, MeetingNotesUpdateSchema]):
    pass


meeting_note_crud = CRUDMeetingNote(MeetingNotes)
