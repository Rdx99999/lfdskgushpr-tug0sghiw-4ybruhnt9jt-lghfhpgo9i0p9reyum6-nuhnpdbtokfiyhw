from fastapi import APIRouter, HTTPException, Query
from typing import List
from app.models.episode import Episode
from app.crud import episode as episode_crud
from bson import ObjectId
from bson.errors import InvalidId

router = APIRouter()

def validate_object_id(id_str: str, field_name: str = "id") -> None:
    """Validate ObjectId format and raise 400 error if invalid"""
    if not id_str or len(id_str) != 24:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid {field_name} '{id_str}'. Must be a valid 24-character hex string."
        )
    try:
        ObjectId(id_str)
    except InvalidId:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid {field_name} '{id_str}'. Must be a valid 24-character hex string."
        )

@router.get("/trending", response_model=List[Episode])
async def get_trending_episodes(
    limit: int = Query(10, le=50)
):
    """Get trending episodes sorted by view count"""
    return await episode_crud.get_trending_episodes(limit)

@router.get("/anime/{anime_id}/season/{season_number}", response_model=List[Episode])
async def get_episodes_by_anime_season(
    anime_id: str,
    season_number: int,
    limit: int = Query(100, le=1000),
    skip: int = Query(0, ge=0)
):
    """Get episodes by anime ID and season number"""
    validate_object_id(anime_id, "anime_id")

    episodes = await episode_crud.get_episodes_for_season(anime_id, season_number, limit, skip)
    if not episodes:
        raise HTTPException(status_code=404, detail="No episodes found")
    return episodes

@router.post("/{episode_id}/view")
async def increment_view_count(episode_id: str):
    """Increment episode view count - Critical for analytics and trending algorithms"""
    validate_object_id(episode_id, "episode_id")
    
    result = await episode_crud.increment_view_count(episode_id)
    if not result:
        raise HTTPException(status_code=404, detail="Episode not found")
    return {"message": "View count incremented"}

@router.get("/{slug}")
async def get_episode_by_slug(slug: str):
    """Get episode by slug"""
    episode = await episode_crud.get_episode_by_slug(slug)
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    return episode

@router.get("/debug/anime-ids")
async def get_anime_ids():
    """Debug endpoint to list all anime IDs that have episodes"""
    from app.database.connection import episode_collection
    pipeline = [
        {"$group": {"_id": "$animeId", "count": {"$sum": 1}}},
        {"$limit": 10}
    ]
    result = await episode_collection.aggregate(pipeline).to_list(length=10)
    return [{"animeId": str(doc["_id"]), "episodeCount": doc["count"]} for doc in result]