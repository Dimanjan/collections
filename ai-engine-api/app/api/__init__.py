# app/api/__init__.py

from fastapi import APIRouter
from .v1 import api_router as v1_api_router

router = APIRouter()
router.include_router(v1_api_router, prefix="/v1")
