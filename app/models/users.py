from typing import TYPE_CHECKING, Optional 
from datetime import date 
from sqlalchemy import Boolean, DateTime, Integer, String, Date, Text, ForeignKey 
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database.base_class import Base
from .base_mixins import BaseModelMixin
if TYPE_CHECKING:
    from .activity_logs import ActivityLog
    from .meetings import Meetings
    from .team_roles import TeamRole
else:
    ActivityLog = "ActivityLog"
    Meetings = "Meetings"
    TeamRole = "TeamRole"

class User(Base, BaseModelMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True) 
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)

     #other informations
    department: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    bio: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # relationships
    activity_logs: Mapped[list["ActivityLog"]] = relationship("ActivityLog", back_populates="user")
    meetings: Mapped[list["Meetings"]] = relationship("Meetings",back_populates="created_by")
    team_roles: Mapped[list["TeamRole"]] = relationship("TeamRole", back_populates="user")