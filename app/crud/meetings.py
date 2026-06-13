from app.models.meetings import Meetings
from app.crud.activity_base import ActivityCRUDBase
from app.schemas.meetings import (
    MeetingCreateSchema,
    MeetingUpdateSchema,
)


class CRUDMeeting(ActivityCRUDBase[Meetings, MeetingCreateSchema, MeetingUpdateSchema]):
    pass


meeting_crud = CRUDMeeting(Meetings)
