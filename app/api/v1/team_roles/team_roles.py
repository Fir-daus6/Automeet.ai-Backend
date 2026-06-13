from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.database import get_async_session
from app.models.team_roles import TeamRole
from app.crud.team_roles import team_role_crud

from app.schemas.team_roles import (
    TeamRoleCreateSchema,
    TeamRoleUpdateSchema,
    TeamRoleResponseSchema,
    TeamRoleListResponseSchema,
    TeamRoleFilters,
)

from app.utils.responses import (
    success_response,
    not_found_response,
    bad_request_response,
)


class TeamRoleRouter:
    def __init__(self):
        self.router = APIRouter()
        self.crud = team_role_crud
        self.router.add_api_route(
            "/",
            self.create_role,
            methods=["POST"],
            status_code=status.HTTP_201_CREATED,
            response_model=TeamRoleResponseSchema,
        )

        self.router.add_api_route(
            "/",
            self.get_roles,
            methods=["GET"],
            response_model=TeamRoleListResponseSchema,
        )

        self.router.add_api_route(
            "/{role_id}",
            self.get_role,
            methods=["GET"],
            response_model=TeamRoleResponseSchema,
        )

        self.router.add_api_route(
            "/{role_id}",
            self.update_role,
            methods=["PUT"],
            response_model=TeamRoleResponseSchema,
        )

        self.router.add_api_route(
            "/{role_id}",
            self.delete_role,
            methods=["DELETE"],
            response_model=TeamRoleResponseSchema,
        )

    async def create_role(
        self,
        data: TeamRoleCreateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        role = await self.crud.create(db=db, obj_in=data)

        return success_response(
            "Team role created successfully",
            data=role,
        )

    async def get_roles(
        self,
        filters: TeamRoleFilters = Depends(),
        db: AsyncSession = Depends(get_async_session),
    ):
        query_filters = []

        if filters.user_id:
            query_filters.append(TeamRole.user_id == filters.user_id)

        if filters.role:
            query_filters.append(TeamRole.role.ilike(f"%{filters.role}%"))

        if filters.status:
            query_filters.append(TeamRole.status == filters.status)

        if filters.search:
            query_filters.append(
                (TeamRole.role.ilike(f"%{filters.search}%"))
                | (TeamRole.status.ilike(f"%{filters.search}%"))
            )

        roles = await self.crud.get_multi(
            db=db,
            query_filters=query_filters,
            **filters.model_dump(exclude_none=True),
        )

        return success_response(
            "Team roles fetched successfully",
            data=roles,
        )

    async def get_role(
        self,
        role_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        role = await self.crud.get(db=db, uuid=role_id)

        if not role:
            return not_found_response("Team role not found")

        return success_response(
            "Team role fetched successfully",
            data=role,
        )

    async def update_role(
        self,
        role_id: str,
        data: TeamRoleUpdateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        role = await self.crud.get(db=db, uuid=role_id)

        if not role:
            return not_found_response("Team role not found")

        updated = await self.crud.update(
            db=db,
            db_obj=role,
            obj_in=data,
        )

        return success_response(
            "Team role updated successfully",
            data=updated,
        )

    async def delete_role(
        self,
        role_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        role = await self.crud.get(db=db, uuid=role_id)

        if not role:
            return not_found_response("Team role not found")

        await self.crud.remove(db=db, db_obj=role)

        return success_response(
            "Team role deleted successfully",
            data=None,
        )