import hashlib
from typing import Any, Dict

def generate_cache_key(prefix: str, **kwargs) -> str:
    """Generate a consistent cache key from parameters"""
    params_str = "_".join(f"{k}:{v}" for k, v in sorted(kwargs.items()) if v is not None)
    if params_str:
        hash_suffix = hashlib.md5(params_str.encode()).hexdigest()[:8]
        return f"{prefix}:{hash_suffix}"
    return prefix

def serialize_for_cache(data: Any) -> Dict:
    """Serialize data for cache storage"""
    if hasattr(data, 'dict'):
        return data.dict(by_alias=True)
    elif isinstance(data, list):
        return [serialize_for_cache(item) for item in data]
    return data

async def set_cache(key: str, value: Any, ttl: int = 1800):
    """Set cache with TTL"""
    try:
        redis_client = await get_redis()
        if value is None:
            # Delete cache entry if value is None
            await redis_client.delete(key)
            return
        serialized_value = json.dumps(value, default=str)
        await redis_client.setex(key, ttl, serialized_value)
    except Exception as e:
        print(f"Redis set error: {e}")