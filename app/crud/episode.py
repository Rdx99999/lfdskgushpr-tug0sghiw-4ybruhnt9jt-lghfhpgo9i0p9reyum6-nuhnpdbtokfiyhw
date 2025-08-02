from typing import List, Optional
from app.models.episode import Episode
from app.database.connection import episode_collection
from app.cache.connection import get_cache, set_cache
from bson import ObjectId
import hashlib
import logging

logger = logging.getLogger(__name__)

async def get_trending_episodes(limit: int = 10) -> List[Episode]:
    """Get trending episodes sorted by view count with caching"""
    cache_key = f"episodes:trending:{limit}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return [Episode(**episode) for episode in cached_result]

    # Query database - return all episodes sorted by view count
    query = {}  # No filter for development
    cursor = episode_collection.find(query).sort("viewCount", -1).limit(limit)
    episode_docs = await cursor.to_list(length=limit)

    episodes = [Episode(**doc) for doc in episode_docs]

    # Cache the result
    await set_cache(cache_key, [episode.dict(by_alias=True) for episode in episodes])

    return episodes

async def get_episodes_for_season(
    anime_id: str, 
    season_number: int, 
    limit: int = 100, 
    skip: int = 0
) -> List[Episode]:
    """Get episodes for a season with caching"""

    cache_key = f"episodes:anime:{anime_id}:season:{season_number}:{limit}:{skip}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return [Episode(**episode) for episode in cached_result]

    # Query database
    query = {
        "animeId": ObjectId(anime_id),
        "seasonNumber": season_number
    }

    cursor = episode_collection.find(query).sort("order", 1).skip(skip).limit(limit)
    episode_docs = await cursor.to_list(length=limit)

    episodes = [Episode(**doc) for doc in episode_docs]

    # Cache the result
    await set_cache(cache_key, [episode.dict(by_alias=True) for episode in episodes])

    return episodes

async def get_episode_by_slug(slug: str) -> Optional[Episode]:
    """Get episode by slug with caching"""
    cache_key = f"episode:slug:{slug}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return Episode(**cached_result)

    # Query database
    episode_doc = await episode_collection.find_one({"slug": slug})
    if not episode_doc:
        return None

    episode = Episode(**episode_doc)

    # Cache the result
    await set_cache(cache_key, episode.dict(by_alias=True))

    return episode

async def increment_view_count(episode_id: str) -> bool:
    """
    Increment episode view count with atomic operation and smart cache invalidation

    This is crucial for:
    - Analytics tracking
    - Trending algorithms 
    - Popular content ranking
    - User engagement metrics
    """

    try:
        # Atomic increment operation - prevents race conditions
        result = await episode_collection.update_one(
            {"_id": ObjectId(episode_id)},
            {"$inc": {"viewCount": 1}}
        )

        if result.modified_count > 0:
            # Get episode data for cache invalidation
            episode_doc = await episode_collection.find_one({"_id": ObjectId(episode_id)})

            if episode_doc:
                # Clear episode-specific cache by slug
                await set_cache(f"episode:slug:{episode_doc['slug']}", None, 1)

                # Clear trending caches - view counts affect trending rankings
                await set_cache("episodes:trending:10", None, 1)
                await set_cache("episodes:trending:20", None, 1)
                await set_cache("episodes:trending:50", None, 1)
                
                # Clear anime trending caches since episode views affect anime trending
                await set_cache("anime:trending:10", None, 1)
                await set_cache("anime:trending:20", None, 1)
                await set_cache("anime:trending:50", None, 1)

                logger.info(f"View count incremented for episode {episode_id}")

            return True

        return False

    except Exception as e:
        logger.error(f"Error incrementing view count for episode {episode_id}: {e}")
        return False