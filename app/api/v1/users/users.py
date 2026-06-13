from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.database import get_async_session
from app.models.users import User
from app.crud.users import user_crud
from app.utils.password import hash_password

from app.schemas.users import (
    UserCreateSchema,
    UserUpdateSchema,
    UserResponseSchema,
    UserListResponseSchema,
    UserFilters,
)

from app.utils.responses import (
    success_response,
    not_found_response,
    bad_request_response,
    conflict_response,
)


class UserRouter:
    def __init__(self):
        self.router = APIRouter()
        self.crud = user_crud

        self.router.add_api_route(
            "/",
            self.create_user,
            methods=["POST"],
            status_code=status.HTTP_201_CREATED,
            response_model=UserResponseSchema,
        )

        self.router.add_api_route(
            "/",
            self.get_users,
            methods=["GET"],
            response_model=UserListResponseSchema,
        )

        self.router.add_api_route(
            "/{user_id}",
            self.get_user,
            methods=["GET"],
            response_model=UserResponseSchema,
        )

        self.router.add_api_route(
            "/{user_id}",
            self.update_user,
            methods=["PUT"],
            response_model=UserResponseSchema,
        )

        self.router.add_api_route(
            "/{user_id}",
            self.delete_user,
            methods=["DELETE"],
            response_model=UserResponseSchema,
        )

    
    async def create_user(
        self,
        data: UserCreateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        data.email = data.email.lower()

        existing = await self.crud.get(db=db, email=data.email)
        if existing:
            return conflict_response("User already exists")

        if data.password != data.confirm_password:
            return bad_request_response("Passwords do not match")

        data.password = hash_password(data.password)
        del data.confirm_password

        user = await self.crud.create(db=db, obj_in=data)

        return success_response(
            "User created successfully",
            data=user,
        )

    
    async def get_users(
        self,
        filters: UserFilters = Depends(),
        db: AsyncSession = Depends(get_async_session),
    ):
        query_filters = []

        if filters.full_name:
            query_filters.append(User.full_name.ilike(f"%{filters.full_name}%"))

        if filters.email:
            query_filters.append(User.email.ilike(f"%{filters.email}%"))

        if filters.department:
            query_filters.append(User.department == filters.department)

        users = await self.crud.get_multi(
            db=db,
            query_filters=query_filters,
            **filters.model_dump(exclude_none=True),
        )

        return success_response(
            "Users fetched successfully",
            data=users,
        )

    
    async def get_user(
        self,
        user_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        user = await self.crud.get(db=db, uuid=user_id)

        if not user:
            return not_found_response("User not found")

        return success_response(
            "User fetched successfully",
            data=user,
        )

    
    async def update_user(
        self,
        user_id: str,
        data: UserUpdateSchema,
        db: AsyncSession = Depends(get_async_session),
    ):
        user = await self.crud.get(db=db, uuid=user_id)

        if not user:
            return not_found_response("User not found")

        if data.password:
            data.password = hash_password(data.password)

        updated_user = await self.crud.update(
            db=db,
            db_obj=user,
            obj_in=data,
        )

        return success_response(
            "User updated successfully",
            data=updated_user,
        )

    
    async def delete_user(
        self,
        user_id: str,
        db: AsyncSession = Depends(get_async_session),
    ):
        user = await self.crud.get(db=db, uuid=user_id)

        if not user:
            return not_found_response("User not found")

        await self.crud.remove(db=db, db_obj=user)

        return success_response(
            "User deleted successfully",
            data=None,
        )