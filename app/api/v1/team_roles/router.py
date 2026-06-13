from fastapi import APIRouter
from .team_roles import TeamRoleRouter

team_role_router = APIRouter()
team_role_router.include_router(
    TeamRoleRouter().router, tags=["Team Roles"]
)