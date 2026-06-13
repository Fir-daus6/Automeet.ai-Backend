from app.models.team_roles import TeamRole
from app.crud.activity_base import ActivityCRUDBase
from app.schemas.team_roles import (
    TeamRoleCreateSchema,
    TeamRoleUpdateSchema,
)


class CRUDTeamRole(ActivityCRUDBase[TeamRole, TeamRoleCreateSchema, TeamRoleUpdateSchema]):
    pass


team_role_crud = CRUDTeamRole(TeamRole)
