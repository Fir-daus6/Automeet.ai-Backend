from fastapi import APIRouter
from .auth import AuthRouter

auth_router = APIRouter()
auth_router.include_router(
    AuthRouter().router, prefix="/auth", tags=["Auth"]
)