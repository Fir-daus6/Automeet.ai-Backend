from typing import List, Optional

from pydantic import BaseModel, Field

from .base_schema import (
    BaseResponseSchema,
    BaseUUIDSchema,
    BaseTotalCountResponseSchema,
)
from .base_filters import BaseFilters


class MeetingTranscriptBaseSchema(BaseModel):
    meeting_id: int = Field(..., description="ID of the related meeting")
    transcript_text: str = Field(..., description="Full transcript text of the meeting")
    language: str = Field(..., description="Language of the transcript (e.g. english)")


class MeetingTranscriptCreateSchema(MeetingTranscriptBaseSchema):
    meeting_id: int = Field(..., description="ID of the related meeting")
    transcript_text: str = Field(..., description="Full transcript text of the meeting")
    language: str = Field(..., description="Language of the transcript (e.g. english)")


class MeetingTranscriptUpdateSchema(BaseModel):
    transcript_text: Optional[str] = Field(None, description="Full transcript text of the meeting")
    language: Optional[str] = Field(None, description="Language of the transcript (e.g. english)")


class MeetingSchema(BaseModel):
    id: Optional[int] = Field(None, description="ID of the meeting")
    title: Optional[str] = Field(None, description="Title of the meeting")


class MeetingTranscriptSchema(BaseUUIDSchema):
    meeting_id: Optional[int] = Field(None, description="ID of the related meeting")
    transcript_text: str = Field(None, description="Full transcript text of the meeting")
    language: str = Field(None, description="Language of the transcript (e.g. english)")

    created_at: str = Field(None, description="Timestamp when the transcript was created")
    updated_at: str = Field(None, description="Timestamp when the transcript was last updated")

    # relationship
    meeting: Optional[MeetingSchema] = Field(None, description="Related meeting details")


class MeetingTranscriptResponseSchema(BaseResponseSchema):
    data: Optional[MeetingTranscriptSchema] = None


class MeetingTranscriptListResponseSchema(BaseResponseSchema):
    data: Optional[List[MeetingTranscriptSchema]] = None


class MeetingTranscriptTotalCountListResponseSchema(BaseTotalCountResponseSchema):
    data: Optional[List[MeetingTranscriptSchema]] = None


class MeetingTranscriptFilters(BaseFilters):
    meeting_id: Optional[int] = Field(None, description="ID of the related meeting")
    language: Optional[str] = Field(None, description="Language of the transcript (e.g. english)")
    search: Optional[str] = Field(None, description="Search transcript text")