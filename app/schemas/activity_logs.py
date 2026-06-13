from datetime import datetime
from typing import Optional, Union, List, Dict, Any

from pydantic import BaseModel, Field, ConfigDict


class ActivityLogBaseSchema(BaseModel):
    """Base schema for activity logs"""

    user_id: Optional[int] = Field(
        None,
        description="ID of the user who performed the action"
    )

    entity: str = Field(
        ...,
        description="The entity affected by the action"
    )

    previous_data: Optional[Union[Dict[str, Any], List[Any]]] = Field(
        None,
        description="Data before the action"
    )

    new_data: Optional[Union[Dict[str, Any], List[Any]]] = Field(
        None,
        description="Data after the action"
    )

    action: str = Field(
        ...,
        description="Action performed (create, update, delete, login, etc.)"
    )

    description: Optional[str] = Field(
        None,
        description="Optional description of the action"
    )

    delete_protection: Optional[bool] = Field(
        True,
        description="Whether this log is protected from deletion"
    )



class ActivityLogCreateSchema(ActivityLogBaseSchema):
    """Schema for creating activity logs"""
    pass



class ActivityLogSchema(ActivityLogBaseSchema):
    """Activity log response schema"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)



class UserSchema(BaseModel):
    id: int
    email: Optional[str] = None
    username: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class ActivityLogDetailSchema(ActivityLogSchema):
    """Activity log with user relationship"""

    user: Optional[UserSchema] = None


class ActivityLogResponseSchema(BaseModel):
    data: Optional[ActivityLogDetailSchema] = None


class ActivityLogListResponseSchema(BaseModel):
    data: Optional[List[ActivityLogDetailSchema]] = None