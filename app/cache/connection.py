import redis.asyncio as redis
from app.config import settings
import json
from typing import Optional, Any

# Redis client
redis_client: Optional[redis.Redis] = None

async def init_redis():
    """Initialize Redis connection"""
    global redis_client
    try:
        redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)
        await redis_client.ping()
        print("Redis connection successful")
    except Exception as e:
        print(f"Redis connection failed: {e}")
        redis_client = None

async def close_redis():
    """Close Redis connection"""
    if redis_client:
        await redis_client.close()

async def get_cache(key: str) -> Optional[Any]:
    """Get value from cache"""
    if not redis_client:
        return None
    try:
        value = await redis_client.get(key)
        return json.loads(value) if value else None
    except Exception as e:
        print(f"Cache get error: {e}")
        return None

async def set_cache(key: str, value: Any, ttl: int = None) -> bool:
    """Set value in cache"""
    if not redis_client:
        return False
    try:
        ttl = ttl or settings.CACHE_TTL
        await redis_client.setex(key, ttl, json.dumps(value, default=str))
        return True
    except Exception as e:
        print(f"Cache set error: {e}")
        return False

async def delete_cache(key: str) -> bool:
    """Delete value from cache"""
    if not redis_client:
        return False
    try:
        await redis_client.delete(key)
        return True
    except Exception as e:
        print(f"Cache delete error: {e}")
        return False