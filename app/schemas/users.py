from datetime import datetime
from typing import List, Optional, Literal, Annotated

from pydantic import BaseModel, EmailStr, Field, constr

from .base_schema import (
    BaseResponseSchema,
    BaseUUIDSchema,
    BaseTotalCountResponseSchema,
)
from .base_filters import BaseFilters


PasswordStr = Annotated[str, constr(min_length=8, max_length=72)]


class UserBaseSchema(BaseModel):
    full_name: str = Field(..., description="Full name of the user")
    email: EmailStr = Field(..., description="Email address of the user")
    department: Optional[str] = Field(None, description="Department of the user")
    bio: Optional[str] = Field(None, description="Short biography of the user")


class UserCreateSchema(UserBaseSchema):
    password: PasswordStr
    confirm_password: PasswordStr


class UserUpdateSchema(BaseModel):
    full_name: Optional[str] = Field(None, description="Full name of the user")
    email: Optional[EmailStr] = Field(None, description="Email address of the user")
    password: Optional[PasswordStr] = Field(None, description="Password of the user")
    department: Optional[str] = Field(None, description="Department of the user")
    bio: Optional[str] = Field(None, description="Short biography of the user")


class ActivityLogSchema(BaseModel):
    id: Optional[int] = Field(None, description="ID of the activity log")
    entity: str = Field(..., description="Entity associated with the activity")
    action: str = Field(..., description="Action performed")
    created_at: datetime = Field(..., description="Timestamp of when the activity was created")


class MeetingSchema(BaseModel):
    id: Optional[int] = Field(None, description="ID of the meeting")
    title: Optional[str] = Field(None, description="Title of the meeting")
    created_at: datetime = Field(..., description="Timestamp of when the meeting was created")


class TeamRoleSchema(BaseModel):
    id: int = Field(..., description="ID of the team role")
    role_name: str = Field(..., description="Name of the team role")
    created_at: datetime = Field(..., description="Timestamp of when the team role was created")


class UserSchema(BaseUUIDSchema):
    full_name: str = Field(..., description="Full name of the user")
    email: EmailStr = Field(..., description="Email address of the user")
    department: Optional[str] = Field(None, description="Department of the user")
    bio: Optional[str] = Field(None, description="Short biography of the user")

    created_at: datetime = Field(..., description="Timestamp when the user was created")
    updated_at: datetime = Field(..., description="Timestamp when the user was last updated")

    # relationships
    activity_logs: Optional[List[ActivityLogSchema]] = Field(None, description="List of activity logs")
    meetings: Optional[List[MeetingSchema]] = Field(None, description="List of meetings")
    team_roles: Optional[List[TeamRoleSchema]] = Field(None, description="List of team roles")


class UserResponseSchema(BaseResponseSchema):
    data: Optional[UserSchema] = Field(None, description="User data")


class UserLoginResponseSchema(BaseResponseSchema):
    access_token: str = Field(..., description="JWT access token")
    refresh_token: Optional[str] = Field(None, description="JWT refresh token")
    data: Optional[UserSchema] = Field(None, description="Authenticated user data")


class UserListResponseSchema(BaseResponseSchema):
    data: Optional[List[UserSchema]] = Field(None, description="List of users")


class UserTotalCountListResponseSchema(BaseTotalCountResponseSchema):
    data: Optional[List[UserSchema]] = Field(None, description="List of users")



class UserFilters(BaseFilters):
    full_name: Optional[str] = Field(None, description="Filter by full name")
    email: Optional[EmailStr] = Field(None, description="Filter by email")
    department: Optional[str] = Field(None, description="Filter by department")
    search: Optional[str] = Field(None, description="Search by full name or email")