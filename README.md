
# Anime Streaming API

A high-performance, horizontally scalable FastAPI application for anime streaming services. This API provides efficient read operations from MongoDB with Redis caching for optimal performance.

## Features

- **FastAPI Framework**: Asynchronous, high-performance API
- **MongoDB Integration**: Using Motor for async database operations
- **Redis Caching**: Cache-aside pattern for optimal performance
- **Horizontal Scalability**: Stateless design for easy scaling
- **Comprehensive Indexing**: Optimized database queries

## Architecture

The API follows a layered architecture:
- **API Layer**: FastAPI routes and request handling
- **CRUD Layer**: Database interaction logic with caching
- **Models**: Pydantic models for data validation
- **Database**: MongoDB collections with optimized indexes
- **Cache**: Redis integration for performance

## Endpoints

### Anime Endpoints
- `GET /api/v1/anime/{slug}` - Get anime by slug
- `GET /api/v1/anime/` - Filter animes with parameters
- `GET /api/v1/anime/search/?q={query}` - Search animes by title

### Episode Endpoints
- `GET /api/v1/episodes/trending` - Get trending episodes
- `GET /api/v1/episodes/anime/{anime_id}/season/{season_number}` - Get season episodes
- `GET /api/v1/episodes/{slug}` - Get episode by slug
- `POST /api/v1/episodes/{episode_id}/view` - Increment view count

## Environment Variables

```bash
MONGO_URI=mongodb://localhost:27017
REDIS_URL=redis://localhost:6379
API_PORT=5000
CACHE_TTL=1800
```

## Running the Application

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set environment variables for MongoDB and Redis connections

3. Run the application:
```bash
python main.py
```

The API will be available at `http://0.0.0.0:5000`

## Performance Features

- **Cache-Aside Pattern**: All read operations check Redis first
- **Optimized Queries**: Uses indexed fields for fast database access
- **Async Operations**: Non-blocking I/O for high concurrency
- **Connection Pooling**: Efficient database connection management

## Database Schema

The API works with two MongoDB collections:
- `animes`: Anime metadata and season information
- `episodes`: Individual episode data with streaming details

See `DATABASE_SCHEMA.md` for complete schema documentation.
