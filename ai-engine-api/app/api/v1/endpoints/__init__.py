# app/api/v1/endpoints/__init__.py

from .items import router as items_router
from .users import router as users_router
from .marketing import router as marketing_router  # Ensure marketing.py defines router

from fastapi import APIRouter

api_router = APIRouter()

# Include the items router
api_router.include_router(items_router, prefix="/items", tags=["items"])

# Include the users router
api_router.include_router(users_router, prefix="/users", tags=["users"])

# Include the marketing router
api_router.include_router(marketing_router, prefix="/marketing", tags=["marketing"])
