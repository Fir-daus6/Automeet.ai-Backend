from datetime import datetime, timezone

from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database.database import get_async_session
from app.models.users import User
from app.crud.users import user_crud

from app.schemas.users import (
    UserCreateSchema,
    UserResponseSchema,
    UserLoginResponseSchema,
)

from app.utils.password import hash_password, verify_password
from app.utils.security import create_access_token, create_refresh_token
from app.utils.responses import (
    success_response,
    bad_request_response,
    not_found_response,
    conflict_response,
    created_response
)


class AuthRouter:
    def __init__(self):
        self.router = APIRouter()
        self.crud = user_crud

        # routes
        self.router.add_api_route(
            "/register/",
            self.register,
            methods=["POST"],
            response_model=UserResponseSchema,
            status_code=status.HTTP_201_CREATED,
        )

        self.router.add_api_route(
            "/login/",
            self.login,
            methods=["POST"],
            response_model=UserLoginResponseSchema,
        )

        self.router.add_api_route(
            "/me/",
            self.me,
            methods=["GET"],
        )

        self.router.add_api_route(
            "/forgot-password/",
            self.forgot_password,
            methods=["POST"],
        )

        self.router.add_api_route(
            "/reset-password/",
            self.reset_password,
            methods=["POST"],
        )

    
    async def register(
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

        return created_response(
            "Account created successfully",
            data=user,
        )

    
    async def login(
        self,
        data: OAuth2PasswordRequestForm = Depends(),
        db: AsyncSession = Depends(get_async_session),
    ):
        user = await self.crud.get(db=db, email=data.username.lower())

        if not user:
            return bad_request_response("Invalid credentials")

        if not verify_password(data.password, user.password):
            return bad_request_response("Invalid credentials")

        if not user.is_active:
            return bad_request_response("Account inactive")

        access_token = create_access_token(str(user.uuid))
        refresh_token = create_refresh_token(str(user.uuid))

        return {
            "status": 200,
            "detail": "Login successful",
            "access_token": access_token,
            "refresh_token": refresh_token,
            "data": user,
        }

    
    async def me(
        self,
        db: AsyncSession = Depends(get_async_session),
    ):
        return success_response("User profile endpoint ready")

    
    async def forgot_password(
        self,
        data: dict,
        db: AsyncSession = Depends(get_async_session),
    ):
        user = await self.crud.get(db=db, email=data.get("email").lower())

        if not user:
            return not_found_response("User not found")

        return success_response("Password reset requested")

    
    async def reset_password(
        self,
        data: dict,
        db: AsyncSession = Depends(get_async_session),
    ):
        user = await self.crud.get(db=db, email=data.get("email").lower())

        if not user:
            return not_found_response("User not found")

        await self.crud.update(
            db=db,
            db_obj=user,
            obj_in={
                "password": hash_password(data.get("new_password")),
                "updated_at": datetime.now(timezone.utc),
            },
        )

        return success_response("Password reset successful")