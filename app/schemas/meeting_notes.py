from typing import List, Optional

from pydantic import BaseModel, Field

from .base_schema import (
    BaseResponseSchema,
    BaseUUIDSchema,
    BaseTotalCountResponseSchema,
)
from .base_filters import BaseFilters



class MeetingNotesBaseSchema(BaseModel):
    meeting_id: int = Field(..., description="ID of the related meeting")
    summary: str = Field(..., description="Summary of the meeting")
    action_items: Optional[str] = Field(None, description="Action items from the meeting")


class MeetingNotesCreateSchema(MeetingNotesBaseSchema):
    pass


class MeetingNotesUpdateSchema(BaseModel):
    summary: Optional[str] = Field(None, description="Summary of the meeting")
    action_items: Optional[str] = Field(None, description="Action items from the meeting")


class MeetingSchema(BaseModel):
    id: Optional[int] = Field(None, description="ID of the meeting")
    title: Optional[str] = Field(None, description="Title of the meeting")


class MeetingNotesSchema(BaseUUIDSchema):
    meeting_id: Optional[int] = Field(None, description="ID of the related meeting")
    summary: Optional[str] = Field(None, description="Summary of the meeting")
    action_items: Optional[str] = Field(None, description="Action items from the meeting")

    created_at: str = Field(None, description="Timestamp when the notes were created")
    updated_at: str = Field(None, description="Timestamp when the notes were last updated")

    # relationship
    meeting: Optional[MeetingSchema] = Field(None, description="Related meeting details")


class MeetingNotesResponseSchema(BaseResponseSchema):
    data: Optional[MeetingNotesSchema] = None


class MeetingNotesListResponseSchema(BaseResponseSchema):
    data: Optional[List[MeetingNotesSchema]] = None


class MeetingNotesTotalCountListResponseSchema(BaseTotalCountResponseSchema):
    data: Optional[List[MeetingNotesSchema]] = None



class MeetingNotesFilters(BaseFilters):
    meeting_id: Optional[int] = Field(None, description="Filter by ID of the related meeting")
    search: Optional[str] = Field(None,description="Search in summary or action items",)