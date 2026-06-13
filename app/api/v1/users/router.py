from fastapi import APIRouter
from .users import UserRouter

user_router = APIRouter()
user_router.include_router(
    UserRouter().router, prefix="/users", tags=["Users"]
)