from datetime import datetime
from typing import List, Optional, Literal

from pydantic import BaseModel, Field

from .base_schema import (
    BaseResponseSchema,
    BaseUUIDSchema,
    BaseTotalCountResponseSchema,
  
)
from .base_filters import BaseFilters


class TeamRoleBaseSchema(BaseModel):
    user_id: int = Field(..., description="ID of the user assigned to the role")
    role: str = Field(..., description="Role assigned to the user (e.g. admin, member)")
    status: str = Field("active", description="Status of the role (active/inactive)")


class TeamRoleCreateSchema(TeamRoleBaseSchema):
    pass


class TeamRoleUpdateSchema(BaseModel):
    role: Optional[str] = Field(None, description="Role assigned to the user (e.g. admin, member)")
    status: Optional[str] = Field(None, description="Status of the role (active/inactive)")


class UserSchema(BaseModel):
    id: Optional[int] = Field(None, description="ID of the user")
    full_name: Optional[str] = Field(None, description="Full name of the user")
    email: Optional[str] = Field(None, description="Email address of the user")


class TeamRoleSchema(BaseUUIDSchema):
    user_id: Optional[int] = Field(None, description="ID of the user assigned to the role")
    role: Optional[str] = Field(None, description="Role assigned to the user (e.g. admin, member)")
    status: Optional[str] = Field(None, description="Status of the role (active/inactive)")

    created_at: Optional[datetime] = Field(None, description="Timestamp when the role was created")
    updated_at: Optional[datetime] = Field(None, description="Timestamp when the role was last updated")

    # relationship
    user: Optional[UserSchema] = Field(None, description="User associated with the role")


class TeamRoleResponseSchema(BaseResponseSchema):
    data: Optional[TeamRoleSchema] = None


class TeamRoleListResponseSchema(BaseResponseSchema):
    data: Optional[List[TeamRoleSchema]] = None


class TeamRoleTotalCountListResponseSchema(BaseTotalCountResponseSchema):
    data: Optional[List[TeamRoleSchema]] = None


class TeamRoleFilters(BaseFilters):
    user_id: Optional[int] = Field(None, description="Filter by user ID",)
    role: Optional[str] = Field(None, description="Filter by role",)
    status: Optional[str] = Field(None, description="Filter by status",)
    search: Optional[str] = Field(None, description="Search by role or status",)