from fastapi import APIRouter

from .routes import explorer

api_router = APIRouter()
api_router.include_router(explorer.router)

