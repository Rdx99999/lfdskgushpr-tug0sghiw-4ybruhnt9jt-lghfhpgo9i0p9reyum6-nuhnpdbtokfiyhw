from fastapi import APIRouter, HTTPException, Query, Response
from typing import List, Optional
from app.models.anime import Anime
from app.crud import anime as anime_crud
import json

router = APIRouter()

@router.options("/")
@router.options("/{path:path}")
async def options_handler(response: Response):
    """Handle CORS preflight requests"""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "*"
    response.headers["Access-Control-Max-Age"] = "86400"
    return {}

@router.get("/", response_model=List[Anime])
async def get_anime_list(
    response: Response,
    limit: int = Query(10, le=100),
    skip: int = Query(0, ge=0),
    genres: Optional[List[str]] = Query(None),
    status: Optional[str] = Query(None),
    type: Optional[str] = Query(None),
    sort_by: Optional[str] = Query("createdAt"),
    sort_order: Optional[int] = Query(-1)
):
    """Get list of anime with filtering and pagination"""
    # Add response headers for browser compatibility
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "*"

    # Convert single genre string to list if necessary
    genre_list = None
    if genres:
        genre_list = [genres] if isinstance(genres, str) else genres

    # Validate sort_order - must be 1 or -1
    if sort_order not in [1, -1]:
        raise HTTPException(
            status_code=422,
            detail=[{
                "loc": ["query", "sort_order"],
                "msg": "sort_order must be 1 (ascending) or -1 (descending)",
                "type": "value_error",
                "input": sort_order
            }]
        )

    result = await anime_crud.filter_animes(
        limit=limit,
        skip=skip,
        genres=genres,
        status=status,
        type=type,
        sort_by=sort_by,
        sort_order=sort_order
    )

    # Ensure we return a proper list even if empty
    if not result:
        return []

    return result

@router.get("/trending", response_model=List[Anime])
async def get_trending_animes(
    response: Response,
    limit: int = Query(10, le=50)
):
    """Get trending animes based on aggregated episode view counts"""
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    response.headers["Access-Control-Allow-Origin"] = "*"

    return await anime_crud.get_trending_animes(limit)

@router.get("/search/", response_model=List[Anime])
async def search_animes(
    response: Response,
    q: str = Query(..., description="Search query"),
    limit: int = Query(10, le=100),
    skip: int = Query(0, ge=0)
):
    """Basic search animes by title with fuzzy matching"""
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    response.headers["Access-Control-Allow-Origin"] = "*"

    return await anime_crud.search_animes(q, limit, skip)

@router.get("/search/advanced/", response_model=List[Anime])
async def advanced_search_animes(
    response: Response,
    q: str = Query(..., description="Search query"),
    limit: int = Query(20, le=100),
    skip: int = Query(0, ge=0),
    min_score: float = Query(15.0, ge=0.0, le=100.0, description="Minimum relevance score (0-100)"),
    fuzzy: bool = Query(True, description="Enable fuzzy matching for typo tolerance")
):
    """Advanced search with fuzzy matching, typo tolerance, and relevance scoring"""
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    response.headers["Access-Control-Allow-Origin"] = "*"

    return await anime_crud.search_animes_advanced(
        query=q,
        limit=limit,
        skip=skip,
        min_score=min_score,
        include_fuzzy=fuzzy
    )

@router.get("/search/suggest/", response_model=List[str])
async def search_suggestions(
    response: Response,
    q: str = Query(..., description="Partial search query"),
    limit: int = Query(10, le=20)
):
    """Get search suggestions for autocomplete"""
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    response.headers["Access-Control-Allow-Origin"] = "*"

    if len(q.strip()) < 2:
        raise HTTPException(
            status_code=422,
            detail=[{
                "loc": ["query", "q"],
                "msg": "Query parameter 'q' must be at least 2 characters long",
                "type": "value_error.any_str.min_length",
                "input": q
            }]
        )

    # Get suggestions from anime titles
    suggestions = await anime_crud.get_search_suggestions(q, limit)
    return suggestions

@router.get("/{slug}")
async def get_anime_by_slug(slug: str, response: Response):
    """Get anime by slug"""
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    response.headers["Access-Control-Allow-Origin"] = "*"

    anime = await anime_crud.get_anime_by_slug(slug)
    if not anime:
        raise HTTPException(status_code=404, detail="Anime not found")
    return anime