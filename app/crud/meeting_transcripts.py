from app.models.meeting_transcripts import MeetingTranscript
from app.crud.activity_base import ActivityCRUDBase
from app.schemas.meeting_transcripts import (
    MeetingTranscriptCreateSchema,
    MeetingTranscriptUpdateSchema,
)


class CRUDMeetingTranscript(ActivityCRUDBase[MeetingTranscript, MeetingTranscriptCreateSchema, MeetingTranscriptUpdateSchema]):
    pass


meeting_transcript_crud = CRUDMeetingTranscript(MeetingTranscript)
