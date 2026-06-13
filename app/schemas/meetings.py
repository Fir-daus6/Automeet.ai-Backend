from datetime import datetime
from typing import List, Optional, Literal

from pydantic import BaseModel, Field

from .base_schema import (
    BaseResponseSchema,
    BaseUUIDSchema,
    BaseTotalCountResponseSchema,
)
from .base_filters import BaseFilters


#LITERALS
MeetingDuration = Literal["30 minutes", "1 hour", "1.5 hours", "2 hours"]
MeetingPlatform = Literal["Zoom", "Google Meet", "Microsoft Teams", "Slack Huddle"]
MeetingStatus = Literal["scheduled", "in_progress", "completed", "cancelled"]


class MeetingBaseSchema(BaseModel):
    title: str = Field(..., description="Meeting title")
    date: datetime = Field(..., description="Meeting date and time")
    duration: MeetingDuration = Field(..., description="Duration of the meeting")
    platform: MeetingPlatform = Field(..., description="Platform used for meeting")
    participants: Optional[str] = Field(None, description="Participants (comma-separated or string)")
    description: Optional[str] = Field(None, description="Meeting description")
    status: MeetingStatus = Field(..., description="Current status of the meeting")
    created_by_id: int = Field(..., description="User ID who created the meeting")
    scheduled_at: datetime = Field(..., description="Scheduled time of meeting")


class MeetingCreateSchema(MeetingBaseSchema):
    title: str = Field(..., description="Meeting title")
    date: datetime = Field(..., description="Meeting date and time")
    duration: MeetingDuration = Field(..., description="Duration of the meeting")
    platform: MeetingPlatform = Field(..., description="Platform used for meeting")
    participants: Optional[str] = Field(None, description="Participants (comma-separated or string)")
    description: Optional[str] = Field(None, description="Meeting description")
    status: MeetingStatus = Field(..., description="Current status of the meeting")
    created_by_id: int = Field(..., description="User ID who created the meeting")
    scheduled_at: datetime = Field(..., description="Scheduled time of meeting")


class MeetingUpdateSchema(BaseModel):
    title: Optional[str] = Field(None, description="Meeting title")
    date: Optional[datetime] = Field(None, description="Meeting date and time")
    duration: Optional[MeetingDuration] = Field(None, description="Duration of the meeting")
    platform: Optional[MeetingPlatform] = Field(None, description="Platform used for meeting")
    participants: Optional[str] = Field(None, description="Participants (comma-separated or string)")
    description: Optional[str] = Field(None, description="Meeting description")
    status: Optional[MeetingStatus] = Field(None, description="Current status of the meeting")
    scheduled_at: Optional[datetime] = Field(None, description="Scheduled time of meeting")


class UserSchema(BaseModel):
    id: Optional[int] = Field(None, description="User ID")
    full_name: Optional[str] = Field(None, description="Full name of the user")
    email: Optional[str] = Field(None, description="Email address of the user")


class MeetingSchema(BaseUUIDSchema):
    title: Optional[str] = Field(None, description="Meeting title")
    date: Optional[datetime] = Field(None, description="Meeting date and time")
    duration: Optional[MeetingDuration] = Field(None, description="Duration of the meeting")
    platform: Optional[MeetingPlatform] = Field(None, description="Platform used for meeting")
    participants: Optional[str] = Field(None, description="Participants (comma-separated or string)")
    description: Optional[str] = Field(None, description="Meeting description")
    status: Optional[MeetingStatus] = Field(None, description="Current status of the meeting")
    created_by_id: Optional[int] = Field(None, description="User ID who created the meeting")
    scheduled_at: Optional[datetime] = Field(None, description="Scheduled time of meeting")

    created_at: Optional[datetime] = Field(None, description="Time when the meeting was created")
    updated_at: Optional[datetime] = Field(None, description="Time when the meeting was last updated")

    # relationship
    created_by: Optional[UserSchema] = Field(None, description="User who created the meeting")


class MeetingResponseSchema(BaseResponseSchema):
    data: Optional[MeetingSchema] = None


class MeetingListResponseSchema(BaseResponseSchema):
    data: Optional[List[MeetingSchema]] = None


class MeetingTotalCountListResponseSchema(BaseTotalCountResponseSchema):
    data: Optional[List[MeetingSchema]] = None



class MeetingFilters(BaseFilters):
    title: Optional[str] = Field(None, description="Meeting title")
    platform: Optional[MeetingPlatform] = Field(None, description="Meeting platform")
    status: Optional[MeetingStatus] = Field(None, description="Meeting status")
    created_by_id: Optional[int] = Field(None, description="User ID who created the meeting")
    search: Optional[str] = Field(None, description="Search by title or description")