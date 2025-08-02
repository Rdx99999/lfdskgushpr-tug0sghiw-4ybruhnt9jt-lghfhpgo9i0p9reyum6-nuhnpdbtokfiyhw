from typing import List, Optional
from app.models.anime import Anime
from app.database.connection import anime_collection
from app.cache.connection import get_cache, set_cache
from bson import ObjectId
import hashlib
import re
from app.utils.search import search_engine
import logging

logger = logging.getLogger(__name__)

async def get_anime_by_slug(slug: str) -> Optional[Anime]:
    """Get anime by slug with caching"""
    cache_key = f"anime:slug:{slug}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        logger.info(f"Cache hit for anime:slug:{slug}")
        return Anime(**cached_result)

    # Query database
    anime_doc = await anime_collection.find_one({"slug": slug})
    if not anime_doc:
        return None

    anime = Anime(**anime_doc)

    # Cache the result
    await set_cache(cache_key, anime.dict(by_alias=True))

    return anime

async def filter_animes(
    genres: Optional[List[str]] = None,
    status: Optional[str] = None,
    type: Optional[str] = None,
    sort_by: str = "rating",
    sort_order: int = -1,
    limit: int = 10,
    skip: int = 0
) -> List[Anime]:
    """Filter animes with caching"""

    # Create cache key from parameters
    cache_params = f"{genres}_{status}_{type}_{sort_by}_{sort_order}_{limit}_{skip}"
    cache_key = f"anime:filter:{hashlib.md5(cache_params.encode()).hexdigest()}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return [Anime(**anime) for anime in cached_result]

    # Build query
    query = {}
    if genres:
        # Handle comma-separated genres from single parameter
        processed_genres = []
        for genre_param in genres:
            if "," in genre_param:
                # Split comma-separated genres
                processed_genres.extend([g.strip() for g in genre_param.split(",")])
            else:
                processed_genres.append(genre_param.strip())

        # Use regex for partial matching to handle compound genres like "Action & Adventure"
        genre_conditions = []
        for genre in processed_genres:
            # Create case-insensitive regex pattern for partial matching
            genre_conditions.append({"genres": {"$regex": f".*{genre}.*", "$options": "i"}})

        if len(genre_conditions) == 1:
            # Single genre condition
            query.update(genre_conditions[0])
        else:
            # Multiple genres - use $and for AND operation
            query["$and"] = genre_conditions
    if status:
        query["status"] = status
    if type:
        query["type"] = type

    # Build sort
    sort_field = sort_by if sort_by in ["rating", "releaseDate", "createdAt", "updatedAt"] else "rating"
    if sort_field == "title.english":
        sort_field = "title.english"

    # Validate sort_order - MongoDB only accepts 1 (ascending) or -1 (descending)
    if sort_order not in [1, -1]:
        sort_order = -1  # Default to descending

    try:
        # Query database
        cursor = anime_collection.find(query).sort(sort_field, sort_order).skip(skip).limit(limit)
        anime_docs = await cursor.to_list(length=limit)

        animes = [Anime(**doc) for doc in anime_docs]

        # Cache the result
        await set_cache(cache_key, [anime.dict(by_alias=True) for anime in animes])

        return animes
    except Exception as e:
        logger.error(f"Database error in filter_animes: {e}")
        return []

async def search_animes(query: str, limit: int = 10, skip: int = 0) -> List[Anime]:
    """Search animes by title with caching"""

    cache_key = f"anime:search:{hashlib.md5(f'{query}_{limit}_{skip}'.encode()).hexdigest()}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return [Anime(**anime) for anime in cached_result]

    # Text search query
    search_query = {
        "$text": {"$search": query}
    }

    # Query database
    cursor = anime_collection.find(search_query).skip(skip).limit(limit)
    anime_docs = await cursor.to_list(length=limit)

    animes = [Anime(**doc) for doc in anime_docs]

    # Cache the result
    await set_cache(cache_key, [anime.dict(by_alias=True) for anime in animes])

    return animes

async def get_trending_animes(limit: int = 10) -> List[Anime]:
    """Get trending animes based on aggregated episode view counts"""
    from app.database.connection import episode_collection

    cache_key = f"anime:trending:{limit}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return [Anime(**anime) for anime in cached_result]

    # Aggregate pipeline to sum view counts by anime
    pipeline = [
        {
            "$group": {
                "_id": "$animeId",
                "totalViews": {"$sum": "$viewCount"}
            }
        },
        {
            "$sort": {"totalViews": -1}
        },
        {
            "$limit": limit
        },
        {
            "$lookup": {
                "from": "animes",
                "localField": "_id",
                "foreignField": "_id",
                "as": "anime"
            }
        },
        {
            "$unwind": "$anime"
        },
        {
            "$replaceRoot": {"newRoot": "$anime"}
        }
    ]

    # Execute aggregation
    cursor = episode_collection.aggregate(pipeline)
    anime_docs = await cursor.to_list(length=limit)

    animes = [Anime(**doc) for doc in anime_docs]

    # Cache the result
    await set_cache(cache_key, [anime.dict(by_alias=True) for anime in animes])

    return animes

async def get_search_suggestions(query: str, limit: int = 10) -> List[str]:
    """Get search suggestions for autocomplete"""
    if not query or len(query.strip()) < 2:
        return []

    cache_key = f"anime:suggestions:{hashlib.md5(query.lower().encode()).hexdigest()}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return cached_result

    normalized_query = search_engine.normalize_text(query)

    # Build regex for autocomplete matching
    regex_pattern = f"^{re.escape(normalized_query)}"

    # Search in titles and genres
    pipeline = [
        {
            "$match": {
                "$or": [
                    {"title.english": {"$regex": regex_pattern, "$options": "i"}},
                    {"title.japanese": {"$regex": regex_pattern, "$options": "i"}},
                    {"genres": {"$regex": regex_pattern, "$options": "i"}},
                    {"tags": {"$regex": regex_pattern, "$options": "i"}}
                ]
            }
        },
        {
            "$project": {
                "suggestions": [
                    "$title.english",
                    "$title.japanese",
                    {"$reduce": {
                        "input": "$genres",
                        "initialValue": [],
                        "in": {"$concatArrays": ["$$value", [{"$toString": "$$this"}]]}
                    }}
                ]
            }
        },
        {"$limit": limit * 2}
    ]

    cursor = anime_collection.aggregate(pipeline)
    results = await cursor.to_list(length=limit * 2)

    # Flatten and filter suggestions
    suggestions = set()
    for result in results:
        for suggestion_list in result.get('suggestions', []):
            if isinstance(suggestion_list, list):
                for suggestion in suggestion_list:
                    if suggestion and len(suggestion) >= len(query):
                        norm_suggestion = search_engine.normalize_text(suggestion)
                        if norm_suggestion.startswith(normalized_query):
                            suggestions.add(suggestion)
            elif isinstance(suggestion_list, str) and len(suggestion_list) >= len(query):
                norm_suggestion = search_engine.normalize_text(suggestion_list)
                if norm_suggestion.startswith(normalized_query):
                    suggestions.add(suggestion_list)

    # Sort by length and relevance
    sorted_suggestions = sorted(list(suggestions), key=lambda x: (len(x), x.lower()))[:limit]

    return sorted_suggestions

async def search_animes_advanced(
    query: str, 
    limit: int = 20, 
    skip: int = 0,
    min_score: float = 15.0,
    include_fuzzy: bool = True
) -> List[Anime]:
    """Advanced search with fuzzy matching and relevance scoring"""

    cache_key = f"anime:advanced_search:{hashlib.md5(f'{query}_{limit}_{skip}_{min_score}_{include_fuzzy}'.encode()).hexdigest()}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return [Anime(**anime) for anime in cached_result]

    # Get all anime documents for advanced processing
    all_animes_cursor = anime_collection.find({})
    all_animes = await all_animes_cursor.to_list(length=None)

    if not all_animes:
        return []

    # Calculate relevance scores for each anime
    scored_results = []
    for anime_doc in all_animes:
        try:
            relevance_data = search_engine.calculate_anime_relevance(query, anime_doc)

            if relevance_data['total_score'] >= min_score:
                scored_results.append(relevance_data)
        except Exception as e:
            # Skip problematic documents
            continue

    # Sort by relevance score (highest first)
    scored_results.sort(key=lambda x: x['total_score'], reverse=True)

    # Apply pagination
    paginated_results = scored_results[skip:skip + limit]

    # Extract anime objects
    animes = [Anime(**result['anime']) for result in paginated_results]

    # Cache the result
    await set_cache(cache_key, [anime.dict(by_alias=True) for anime in animes], ttl=1800)

    return animes

async def get_search_suggestions(query: str, limit: int = 10) -> List[str]:
    """Get search suggestions for autocomplete"""
    if not query or len(query.strip()) < 2:
        return []

    cache_key = f"anime:suggestions:{hashlib.md5(query.lower().encode()).hexdigest()}"

    # Try cache first
    cached_result = await get_cache(cache_key)
    if cached_result:
        return cached_result

    normalized_query = search_engine.normalize_text(query)

    # Build regex for autocomplete matching
    regex_pattern = f"^{re.escape(normalized_query)}"

    # Search in titles and genres
    pipeline = [
        {
            "$match": {
                "$or": [
                    {"title.english": {"$regex": regex_pattern, "$options": "i"}},
                    {"title.japanese": {"$regex": regex_pattern, "$options": "i"}},
                    {"genres": {"$regex": regex_pattern, "$options": "i"}},
                    {"tags": {"$regex": regex_pattern, "$options": "i"}}
                ]
            }
        },
        {
            "$project": {
                "suggestions": [
                    "$title.english",
                    "$title.japanese",
                    {"$reduce": {
                        "input": "$genres",
                        "initialValue": [],
                        "in": {"$concatArrays": ["$$value", [{"$toString": "$$this"}]]}
                    }}
                ]
            }
        },
        {"$limit": limit * 2}
    ]

    cursor = anime_collection.aggregate(pipeline)
    results = await cursor.to_list(length=limit * 2)

    # Flatten and filter suggestions
    suggestions = set()
    for result in results:
        for suggestion_list in result.get('suggestions', []):
            if isinstance(suggestion_list, list):
                for suggestion in suggestion_list:
                    if suggestion and len(suggestion) >= len(query):
                        norm_suggestion = search_engine.normalize_text(suggestion)
                        if norm_suggestion.startswith(normalized_query):
                            suggestions.add(suggestion)
            elif isinstance(suggestion_list, str) and len(suggestion_list) >= len(query):
                norm_suggestion = search_engine.normalize_text(suggestion_list)
                if norm_suggestion.startswith(normalized_query):
                    suggestions.add(suggestion_list)

    # Sort by length and relevance
    sorted_suggestions = sorted(list(suggestions), key=lambda x: (len(x), x.lower()))[:limit]

    # Cache suggestions
    await set_cache(cache_key, sorted_suggestions, ttl=3600)

    return sorted_suggestions