# app/api/v1/__init__.py

from fastapi import APIRouter
from .endpoints import items, users, marketing  # Import the marketing router

api_router = APIRouter()
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(marketing.router, prefix="/marketing", tags=["marketing"])
