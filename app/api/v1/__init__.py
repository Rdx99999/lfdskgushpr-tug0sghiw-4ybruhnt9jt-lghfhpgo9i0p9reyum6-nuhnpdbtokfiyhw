
from fastapi import APIRouter
from app.api.v1.routes import anime, episode

api_v1_router = APIRouter()

api_v1_router.include_router(anime.router, prefix="/anime", tags=["anime"])
api_v1_router.include_router(episode.router, prefix="/episodes", tags=["episodes"])
