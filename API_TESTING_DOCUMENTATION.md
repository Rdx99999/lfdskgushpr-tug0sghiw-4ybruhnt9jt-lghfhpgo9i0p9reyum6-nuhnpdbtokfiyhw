# Anime Streaming API - Testing Documentation

## Base URL
```
http://0.0.0.0:5000
```

## Table of Contents
1. [Health Check Endpoints](#health-check-endpoints)
2. [Anime Endpoints](#anime-endpoints)
3. [Episode Endpoints](#episode-endpoints)
4. [Error Responses](#error-responses)
5. [Testing Scenarios](#testing-scenarios)

## Health Check Endpoints

### 1. Root Endpoint
**GET** `/`

**Description:** Basic API information endpoint

**Response:**
```json
{
  "message": "Anime Streaming API",
  "version": "1.0.0"
}
```

**Test Command:**
```bash
curl -X GET "http://0.0.0.0:5000/"
```

### 2. Health Check
**GET** `/health`

**Description:** Health status of the API

**Response:**
```json
{
  "status": "healthy"
}
```

**Test Command:**
```bash
curl -X GET "http://0.0.0.0:5000/health"
```

## Anime Endpoints

### 1. Get Anime by Slug
**GET** `/api/v1/anime/{slug}`

**Description:** Retrieve detailed information about a specific anime using its slug

**Parameters:**
- `slug` (path, required): URL-friendly anime identifier (e.g., "jujutsu-kaisen")

**Response Schema:**
```json
{
  "id": "string",
  "title": {
    "english": "string",
    "japanese": "string"
  },
  "slug": "string",
  "description": "string",
  "genres": ["string"],
  "tags": ["string"],
  "type": "string",
  "status": "string",
  "releaseDate": "2020-10-03T00:00:00.000Z",
  "rating": 8.7,
  "thumbnail": "string",
  "coverImage": "string",
  "seasons": [
    {
      "id": "string",
      "seasonNumber": 1,
      "title": "string",
      "totalEpisodes": 24
    }
  ],
  "createdAt": "2023-07-05T18:45:10.278Z",
  "updatedAt": "2023-12-28T20:00:00.000Z"
}
```

**Test Commands:**
```bash
# Get anime by slug
curl -X GET "http://0.0.0.0:5000/api/v1/anime/jujutsu-kaisen"

# Get trending anime (NEW!)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/trending"

# Get top 20 trending anime
curl -X GET "http://0.0.0.0:5000/api/v1/anime/trending?limit=20"

# Get anime list with filters
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=5&genres=Action,Adventure"

# Search anime
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=jujutsu"
```

### 2. Filter Animes
**GET** `/api/v1/anime/`

**Description:** Advanced filtering system for animes with multiple parameters, sorting, and pagination

**Query Parameters:**

| Parameter | Type | Required | Default | Description | Example Values |
|-----------|------|----------|---------|-------------|----------------|
| `genres` | array | No | - | Filter by genres (multiple values supported) | Action, Adventure, Comedy, Drama, Fantasy, Horror, Romance, Sci-Fi, Slice of Life, Sports, Supernatural, Thriller |
| `status` | string | No | - | Filter by anime status | "Ongoing", "Completed", "Hiatus", "Upcoming" |
| `type` | string | No | - | Filter by anime type | "TV", "Movie", "OVA", "ONA", "Special", "Music" |
| `sort_by` | string | No | "rating" | Field to sort by | "rating", "releaseDate", "title.english", "createdAt", "updatedAt" |
| `sort_order` | integer | No | -1 | Sort direction | -1 (descending), 1 (ascending) |
| `limit` | integer | No | 10 | Number of results (max: 100) | 1-100 |
| `skip` | integer | No | 0 | Number of results to skip for pagination | 0, 10, 20, etc. |

**Response Schema:**
```json
[
  {
    "id": "64a5e8d6a3b9c7d4e5f1a2b3",
    "title": {
      "english": "Jujutsu Kaisen",
      "japanese": "呪術廻戦"
    },
    "slug": "jujutsu-kaisen",
    "description": "A story about high school students fighting cursed spirits...",
    "genres": ["Action", "Supernatural", "School"],
    "tags": ["Curse", "Magic", "High School", "Demons"],
    "type": "TV",
    "status": "Ongoing",
    "releaseDate": "2020-10-03T00:00:00.000Z",
    "rating": 8.7,
    "thumbnail": "https://cdn.example.com/thumbnails/jujutsu-kaisen.jpg",
    "coverImage": "https://cdn.example.com/covers/jujutsu-kaisen.jpg",
    "seasons": [
      {
        "id": "64a5e8d6a3b9c7d4e5f1a2b4",
        "seasonNumber": 1,
        "title": "Season 1",
        "totalEpisodes": 24
      }
    ],
    "createdAt": "2023-07-05T18:45:10.278Z",
    "updatedAt": "2023-12-28T20:00:00.000Z"
  }
]
```

**Basic Test Commands:**
```bash
# Get all animes with default parameters (first 10, sorted by rating desc)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/"

# Get animes with custom limit
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=5"

# Get animes with pagination
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=5&skip=10"
```

**Genre Filtering:**
```bash
# Single genre filter
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action"

# Multiple genres (AND operation - anime must have ALL specified genres)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action&genres=Supernatural"

# Popular genre combinations
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Romance&genres=Comedy"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Fantasy&genres=Adventure"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Sci-Fi&genres=Thriller"
```

**Status Filtering:**
```bash
# Currently airing anime
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?status=Ongoing"

# Completed anime
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?status=Completed"

# Anime on hiatus
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?status=Hiatus"

# Upcoming anime
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?status=Upcoming"
```

**Type Filtering:**
```bash
# TV series only
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?type=TV"

# Movies only
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?type=Movie"

# OVA (Original Video Animation)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?type=OVA"

# ONA (Original Net Animation)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?type=ONA"

# Special episodes
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?type=Special"
```

**Sorting Options:**
```bash
# Sort by rating (highest first) - default
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=rating&sort_order=-1"

# Sort by rating (lowest first)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=rating&sort_order=1"

# Sort by release date (newest first)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=releaseDate&sort_order=-1"

# Sort by release date (oldest first)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=releaseDate&sort_order=1"

# Sort by title alphabetically (A-Z)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=title.english&sort_order=1"

# Sort by title reverse alphabetically (Z-A)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=title.english&sort_order=-1"

# Sort by creation date (newest first)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=createdAt&sort_order=-1"

# Sort by last update (most recently updated first)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=updatedAt&sort_order=-1"
```

**Complex Filtering Examples:**
```bash
# High-rated action anime that are completed
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action&status=Completed&sort_by=rating&sort_order=-1&limit=20"

# Ongoing TV series with supernatural elements
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Supernatural&status=Ongoing&type=TV&limit=15"

# Recent romance comedy anime
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Romance&genres=Comedy&sort_by=releaseDate&sort_order=-1"

# Movies sorted by rating with pagination
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?type=Movie&sort_by=rating&sort_order=-1&limit=10&skip=0"

# Fantasy adventure anime with high ratings
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Fantasy&genres=Adventure&sort_by=rating&sort_order=-1&limit=25"
```

**Pagination Examples:**
```bash
# First page (results 1-10)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=10&skip=0"

# Second page (results 11-20)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=10&skip=10"

# Third page (results 21-30)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=10&skip=20"

# Large page size (up to 100 results)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=100&skip=0"

# Small page size for mobile
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=5&skip=0"
```

**Edge Cases and Error Testing:**
```bash
# Maximum limit
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=100"

# Limit exceeding maximum (should be capped at 100)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=999"

# Invalid sort field (should use default)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_by=invalid_field"

# Invalid sort order (should use default)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?sort_order=999"

# Non-existent genre
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=NonExistentGenre"

# Non-existent status
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?status=InvalidStatus"

# Large skip value (beyond available data)
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?skip=99999"
```

**Performance Testing:**
```bash
# Test cache performance (run same query multiple times)
for i in {1..5}; do
  time curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action&status=Ongoing"
done

# Test different query combinations to verify caching
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action" # Cache miss
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action" # Cache hit
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Romance" # Cache miss
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Romance" # Cache hit
```

**Expected Response Codes:**
- `200 OK`: Successful request with results
- `200 OK`: Successful request with empty array (no results found)
- `422 Unprocessable Entity`: Invalid query parameters

### 3. Basic Search Animes
**GET** `/api/v1/anime/search/`

**Description:** Hybrid search combining MongoDB text search with fuzzy matching for typo tolerance

**Features:**
- **Fast Performance**: Uses MongoDB's built-in text indexing first
- **Typo Tolerance**: Falls back to regex-based fuzzy matching
- **Smart Combination**: Merges and deduplicates results from both approaches
- **General Purpose**: Good for most search scenarios

**Query Parameters:**
- `q` (string, required): Search query
- `limit` (integer, optional): Number of results (max: 100, default: 10)
- `skip` (integer, optional): Number of results to skip (default: 0)

**Best For:** Quick searches, autocomplete, general browsing

**Test Commands:**
```bash
# Basic search with typo tolerance
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=jujutsu"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=jujustu"  # Typo handled
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=attack"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=atack"    # Typo handled

# Multi-word search
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=demon%20slayer"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=one%20piece"
```

### 4. Advanced Search Animes
**GET** `/api/v1/anime/search/advanced/`

**Description:** Sophisticated search with comprehensive relevance scoring and customizable precision

**Features:**
- **Relevance Scoring**: Each result gets a calculated relevance score (0-100)
- **Multi-field Weighting**: Different fields have different importance weights
- **Fuzzy Matching**: Advanced algorithm for typo tolerance and similar words
- **Configurable Precision**: Adjust minimum score threshold
- **Detailed Analysis**: Searches across all fields with intelligent ranking

**Field Weights:**
- English Title: 3.0x weight
- Japanese Title: 2.5x weight  
- Genres: 2.0x weight
- Description: 1.5x weight
- Tags: 1.0x weight
- Type/Status: 0.5x/0.3x weight

**Query Parameters:**
- `q` (string, required): Search query
- `limit` (integer, optional): Number of results (max: 100, default: 20)
- `skip` (integer, optional): Number of results to skip (default: 0)
- `min_score` (float, optional): Minimum relevance score 0-100 (default: 15.0)
- `fuzzy` (boolean, optional): Enable fuzzy matching (default: true)

**Best For:** Complex searches, research, finding specific content with high precision

**Test Commands:**
```bash
# Advanced search with high precision
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=jujutsu&min_score=50"

# Fuzzy search for typos
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=atack%20on%20titan&fuzzy=true"

# Genre-based fuzzy search
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=shounen&min_score=20"

# Low precision for broader results
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=fight&min_score=10&limit=30"

# Disable fuzzy matching for exact matches only
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=naruto&fuzzy=false"
```

### 5. Search Endpoint Comparison

| Feature | Basic Search (`/search/`) | Advanced Search (`/search/advanced/`) |
|---------|---------------------------|---------------------------------------|
| **Speed** | ⚡ Fast (MongoDB text index) | 🔄 Moderate (comprehensive analysis) |
| **Typo Tolerance** | ✅ Good (hybrid approach) | ✅ Excellent (fuzzy algorithms) |
| **Relevance Ranking** | 📊 Basic (text score) | 🎯 Advanced (weighted scoring) |
| **Field Coverage** | 📝 Text-indexed fields | 🔍 All fields with weights |
| **Customization** | ⚙️ Limited | ⚙️ Highly configurable |
| **Best Use Cases** | General browsing, autocomplete | Research, specific content finding |
| **Cache Performance** | 🚀 Excellent | 📈 Good |
| **Result Quality** | 👍 Good for exact/close matches | ⭐ Excellent for complex queries |

**When to Use Basic Search:**
- Quick user searches
- Autocomplete functionality  
- General browsing
- Performance is critical

**When to Use Advanced Search:**
- Complex search requirements
- Need precise relevance scoring
- Research and discovery
- Handling varied user input quality

### 6. Search Suggestions (Autocomplete)
**GET** `/api/v1/anime/search/suggest/`

**Description:** Get search suggestions for autocomplete functionality

**Query Parameters:**
- `q` (string, required): Partial search query (minimum 2 characters)
- `limit` (integer, optional): Number of suggestions (max: 20, default: 10)

**Response:** Array of suggestion strings

**Test Commands:**
```bash
# Get suggestions for autocomplete
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/suggest/?q=ju"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/suggest/?q=one"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/suggest/?q=act"

# Limit suggestions
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/suggest/?q=demon&limit=5"
```

### 6. Search Performance Testing
```bash
# Test search performance with various query types
echo "=== EXACT MATCH TEST ==="
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=Jujutsu%20Kaisen"

echo "=== TYPO TOLERANCE TEST ==="
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=Jujustu%20Kasen"

echo "=== FUZZY SEARCH TEST ==="
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=magic%20school"

echo "=== GENRE SEARCH TEST ==="
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/advanced/?q=supernatural%20action"

echo "=== CACHE PERFORMANCE TEST ==="
# First request (cache miss)
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=naruto"
# Second request (cache hit)
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=naruto"
```

### Search Algorithm Features:

1. **Normalization**: Removes accents, converts to lowercase, handles special characters
2. **Match Types**:
   - Exact Match (100 points)
   - Starts With (80 points)
   - Contains (60 points)
   - Fuzzy Match (40 points, 60% similarity threshold)
   - Phonetic Match (30 points)

3. **Field Weights**:
   - English Title: 3.0x
   - Japanese Title: 2.5x
   - Genres: 2.0x
   - Description: 1.5x
   - Tags: 1.0x
   - Type/Status: 0.5x/0.3x

4. **Performance Optimizations**:
   - Redis caching with configurable TTL
   - Combined MongoDB text + regex search
   - Relevance-based result ranking
   - Pagination supportjujutsu"

# Search with pagination
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=action&limit=5&skip=0"

# URL encoded search
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=demon%20slayer"

# Japanese title search
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=呪術廻戦"
```

## Episode Endpoints

### 1. Get Trending Episodes
**GET** `/api/v1/episodes/trending`

**Description:** Get trending episodes sorted by view count

**Query Parameters:**
- `limit` (integer, optional): Number of results (max: 50, default: 10)

**Response Schema:**
```json
[
  {
    "id": "string",
    "animeId": "string",
    "seasonNumber": 1,
    "slug": "string",
    "episodeNumber": 1,
    "order": 1,
    "title": "string",
    "description": "string",
    "episodeType": "main",
    "durationSeconds": 1440,
    "thumbnail": "string",
    "masterPlaylistUrl": "string",
    "availableQualities": ["1080p", "720p", "480p"],
    "availableAudios": ["Japanese", "English"],
    "availableSubtitles": ["English", "Spanish"],
    "viewCount": 543123,
    "createdAt": "2023-07-06T12:00:00.000Z",
    "updatedAt": "2023-07-06T12:00:00.000Z"
  }
]
```

**Test Commands:**
```bash
# Get top 10 trending episodes
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending"

# Get top 20 trending episodes
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending?limit=20"

# Test max limit
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending?limit=50"
```

### 2. Get Episodes for Season
**GET** `/api/v1/episodes/anime/{anime_id}/season/{season_number}`

**Description:** Get all episodes for a specific anime season

**Parameters:**
- `anime_id` (path, required): MongoDB ObjectId of the anime
- `season_number` (path, required): Season number

**Query Parameters:**
- `limit` (integer, optional): Number of results (max: 200, default: 100)
- `skip` (integer, optional): Number of results to skip (default: 0)

**Response Schema:** Same as trending episodes

**Test Commands:**
```bash
# Get episodes for season 1 (replace with actual anime_id)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/688086ad678737fd86939b71/season/1"

# Get episodes with pagination
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/688086ad678737fd86939b71/season/1?limit=10&skip=0"

# Test invalid anime_id format (23 characters instead of 24)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/688086ad678737fd86939b7/season/1"

# Test completely invalid anime_id
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/invalid_id/season/1"

# Test non-existent but valid anime_id format
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/123456789012345678901234/season/1"
```

### 3. Get Episode by Slug
**GET** `/api/v1/episodes/{slug}`

**Description:** Get detailed information about a specific episode

**Parameters:**
- `slug` (path, required): URL-friendly episode identifier

**Response Schema:** Single episode object (same structure as trending episodes)

**Test Commands:**
```bash
# Get episode by slug
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/ryomen-sukuna"

# Test invalid slug (should return 404)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/non-existent-episode"
```

### 4. Increment Episode View Count
**POST** `/api/v1/episodes/{episode_id}/view`

**Description:** Increment the view count for an episode using atomic MongoDB operations with intelligent cache invalidation

**Parameters:**
- `episode_id` (path, required): MongoDB ObjectId of the episode

**Response:**
```json
{
  "message": "View count incremented"
}
```

#### **How View Increment Works Internally**

The view increment API is designed for **high-concurrency, production-ready** view tracking:

1. **ObjectId Validation**: Validates 24-character hex format before processing
2. **Atomic Database Update**: Uses MongoDB's `$inc` operator for race-condition-safe increments
3. **Strategic Cache Invalidation**: Clears related caches to maintain data consistency
4. **Error Handling**: Proper responses for invalid IDs and non-existent episodes

#### **Complete Flow Breakdown**

**Step 1: Route Handler** (`app/api/v1/routes/episode.py`)
```python
@router.post("/{episode_id}/view")
async def increment_view_count(episode_id: str):
    result = await episode_crud.increment_view_count(episode_id)
    if not result:
        raise HTTPException(status_code=404, detail="Episode not found")
    return {"message": "View count incremented"}
```

**Step 2: CRUD Operation** (`app/crud/episode.py`)
- **Validates ObjectId format** (24-character hex string)
- **Atomic increment**: `{"$inc": {"viewCount": 1}}` prevents data corruption
- **Cache invalidation**: Clears episode cache and trending caches
- **Returns success/failure** based on operation result

**Step 3: Cache Strategy**
When a view is incremented successfully:
- Clears episode-specific cache: `episode:slug:{episode_slug}`
- Clears trending caches: `episodes:trending:10`, `episodes:trending:20`, `episodes:trending:50`
- Uses TTL=1 second for immediate cache expiration

#### **Key Features**

- **Race-Condition Safe**: Multiple simultaneous requests won't corrupt data
- **Performance Optimized**: Atomic operations prevent database locks
- **Cache Consistency**: Trending algorithms get fresh view count data
- **Analytics Ready**: Powers trending/popularity features

#### **Test Commands**

**Basic Testing:**
```bash
# Increment view count (using actual episode_id from your database)
curl -X POST "http://0.0.0.0:5000/api/v1/episodes/688085ce678737fd869396fe/view"

# Test with invalid episode_id format
curl -X POST "http://0.0.0.0:5000/api/v1/episodes/invalid_id/view"

# Test with valid format but non-existent episode
curl -X POST "http://0.0.0.0:5000/api/v1/episodes/123456789012345678901234/view"
```

**Concurrency Testing:**
```bash
# Test multiple simultaneous requests (race condition testing)
for i in {1..10}; do
  curl -X POST "http://0.0.0.0:5000/api/v1/episodes/65c2a7f5a9e8b3d4f5g1h2i3/view" &
done
wait

# Verify view count increased by exactly 10
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/episode-slug-here"
```

**Cache Invalidation Testing:**
```bash
# 1. Get trending episodes (cache miss)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending"

# 2. Get again (cache hit - should be faster)
time curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending"

# 3. Increment a view count (invalidates trending cache)
curl -X POST "http://0.0.0.0:5000/api/v1/episodes/65c2a7f5a9e8b3d4f5g1h2i3/view"

# 4. Get trending again (cache miss - should be slower due to cache invalidation)
time curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending"
```

**Expected Response Codes:**
- `200 OK`: View count incremented successfully
- `404 Not Found`: Episode not found (invalid or non-existent episode_id)
- `400 Bad Request`: Invalid ObjectId format

## Error Responses

### 400 Bad Request - Invalid ObjectId
**When ObjectId format is invalid (wrong length or characters):**
```json
{
  "detail": "Invalid anime_id '688086ad678737fd86939b7'. Must be a valid 24-character hex string."
}
```

**When episode_id format is invalid:**
```json
{
  "detail": "Invalid episode_id 'invalid_id'. Must be a valid 24-character hex string."
}
```

### 404 Not Found
**When anime is not found:**
```json
{
  "detail": "Anime not found"
}
```

**When no episodes found for valid anime_id:**
```json
{
  "detail": "No episodes found for anime_id '688086ad678737fd86939b71' season 1"
}
```

**When episode slug doesn't exist:**
```json
{
  "detail": "Episode not found"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["query", "limit"],
      "msg": "ensure this value is less than or equal to 100",
      "type": "value_error.number.not_le",
      "ctx": {"limit_value": 100}
    }
  ]
}
```

### 500 Internal Server Error
```json
{
  "detail": "Database error: <error_message>"
}
```

## Testing Scenarios

### 1. Cache Testing
Test that caching is working properly:

```bash
# First request (cache miss)
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/jujutsu-kaisen"

# Second request (cache hit - should be faster)
time curl -X GET "http://0.0.0.0:5000/api/v1/anime/jujutsu-kaisen"
```

### 2. Pagination Testing
Test pagination works correctly:

```bash
# First page
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=5&skip=0"

# Second page
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=5&skip=5"

# Third page
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=5&skip=10"
```

### 3. Search Testing
Test different search scenarios:

```bash
# Exact title match
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=Jujutsu%20Kaisen"

# Partial match
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=jujutsu"

# Case insensitive
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=JUJUTSU"

# No results
curl -X GET "http://0.0.0.0:5000/api/v1/anime/search/?q=nonexistentanime"
```

### 4. Filter Combinations Testing
Test complex filtering:

```bash
# Multiple filters
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action&genres=Supernatural&status=Ongoing&type=TV"

# Edge cases
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?limit=1&skip=1000"
```

### 5. Load Testing
Test API performance with multiple concurrent requests:

```bash
# Simple load test with curl (run multiple times)
for i in {1..10}; do
  curl -X GET "http://0.0.0.0:5000/api/v1/anime/" &
done
wait
```

### 6. ObjectId Validation Testing
**CRITICAL**: Test proper error handling for invalid ObjectIds:

```bash
# Valid ObjectId format (24 characters) - should work
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/688086ad678737fd86939b71/season/1"

# Invalid ObjectId - 23 characters (should return 400 Bad Request)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/688086ad678737fd86939b7/season/1"

# Invalid ObjectId - too short (should return 400 Bad Request)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/123/season/1"

# Invalid ObjectId - invalid characters (should return 400 Bad Request)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/invalid_anime_id_string/season/1"

# Valid format but non-existent anime (should return 404 Not Found)
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/123456789012345678901234/season/1"

# Test episode increment view with invalid ObjectId
curl -X POST "http://0.0.0.0:5000/api/v1/episodes/invalid_id/view"

# Test episode increment view with valid format but non-existent episode
curl -X POST "http://0.0.0.0:5000/api/v1/episodes/123456789012345678901234/view"
```

**Expected Behavior:**
- **Invalid format**: Returns `400 Bad Request` with clear error message
- **Valid format, non-existent**: Returns `404 Not Found`
- **Valid format, exists**: Returns `200 OK` with data

### 7. Data Consistency Testing
Test that episodes without video files are filtered out:

```bash
# This should only return episodes with masterPlaylistUrl
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending"

# This should only return episodes with video files
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/anime/688086ad678737fd86939b71/season/1"
```

### 8. View Increment Analytics Testing
Test that view increments affect trending algorithms:

```bash
# Step 1: Get current trending list
curl -X GET "http://0.0.0.0:5000### 10. Mixed Case Genre with Regex Matching

**Description:** Test case sensitivity and partial matching in genre filtering

**Request:**
```bash
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=AcTiOn"
```

**Expected Response Status:** 200 ✅ SUCCESS

**Expected Behavior:**
- **Case-insensitive**: "AcTiOn" works same as "Action" 
- **Partial matching**: Finds anime with "Action", "Action & Adventure", "Action Comedy", etc.
- **Regex-based**: Uses MongoDB regex with case-insensitive flag

**Additional Test Cases:**
```bash
# Test various case combinations
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=action"        # lowercase
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=ACTION"        # uppercase  
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=Action"        # proper case
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=AcTiOn"        # mixed case

# Test partial matching with compound genres
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=sci-fi"        # Should match "Sci-Fi & Fantasy"
curl -X GET "http://0.0.0.0:5000/api/v1/anime/?genres=adventure"     # Should match "Action & Adventure"

# All should return equivalent results with anime containing matched genres
```

### 10. Cache Performance Testing
Test that view increments properly invalidate caches:

```bash
# Performance test: Cache hit vs cache miss after view increment
echo "Testing cache performance..."

# 1. Warm up trending cache
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending" > /dev/null

# 2. Time cached request (should be fast)
echo "Cache hit timing:"
time curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending" > /dev/null

# 3. Increment view count (invalidates cache)
curl -X POST "http://0.0.0.0:5000/api/v1/episodes/65c2a7f5a9e8b3d4f5g1h2i3/view" > /dev/null

# 4. Time request after cache invalidation (should be slower)
echo "Cache miss timing after view increment:"
time curl -X GET "http://0.0.0.0:5000/api/v1/episodes/trending" > /dev/null
```

## Performance Expectations

### Response Time Targets
- **Cache Hit**: < 50ms
- **Cache Miss (Simple Query)**: < 200ms
- **Cache Miss (Complex Query)**: < 500ms
- **Search Query**: < 300ms

### Cache TTL
- Default cache expiration: 30 minutes (1800 seconds)

## HLS Streaming Architecture

### **CRITICAL UNDERSTANDING**: Master Playlist URL Structure

The `masterPlaylistUrl` field in episode documents is **NOT just a video file** - it's an **HLS Master Playlist (.m3u8)** that contains **ALL streaming information**:

#### **What the Master Playlist Contains**

The master playlist is a single URL that provides:
- **All Video Qualities**: 1080p, 720p, 480p, 360p
- **All Audio Tracks**: Japanese, English, Hindi, etc.
- **All Subtitle Tracks**: English, Spanish, German, etc.

#### **Database Schema Fields Are Metadata Only**

The following fields in the episodes collection are **for UI display purposes ONLY**:
- `availableQualities`: ["1080p", "720p", "480p"] - Shows quality options in UI
- `availableAudios`: ["Japanese", "English"] - Shows audio options in UI  
- `availableSubtitles`: ["English", "Spanish"] - Shows subtitle options in UI

#### **Example Master Playlist Structure**

```m3u8
#EXTM3U
#EXT-X-VERSION:6

# Audio Groups
#EXT-X-MEDIA:TYPE=AUDIO,GROUP-ID="audio_jp",NAME="Japanese",DEFAULT=YES,AUTOSELECT=YES,LANGUAGE="ja"
#EXT-X-MEDIA:TYPE=AUDIO,GROUP-ID="audio_en",NAME="English",DEFAULT=NO,AUTOSELECT=NO,LANGUAGE="en"

# Subtitle Groups  
#EXT-X-MEDIA:TYPE=SUBTITLES,GROUP-ID="subs",NAME="English",DEFAULT=YES,AUTOSELECT=YES,LANGUAGE="en"
#EXT-X-MEDIA:TYPE=SUBTITLES,GROUP-ID="subs",NAME="Spanish",DEFAULT=NO,AUTOSELECT=NO,LANGUAGE="es"

# Video Quality Variants
#EXT-X-STREAM-INF:BANDWIDTH=5000000,RESOLUTION=1920x1080,CODECS="avc1.640028,mp4a.40.2",AUDIO="audio_jp",SUBTITLES="subs"
1080p/playlist.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=3000000,RESOLUTION=1280x720,CODECS="avc1.64001f,mp4a.40.2",AUDIO="audio_jp",SUBTITLES="subs"
720p/playlist.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=1500000,RESOLUTION=854x480,CODECS="avc1.64001e,mp4a.40.2",AUDIO="audio_jp",SUBTITLES="subs"
480p/playlist.m3u8
```

#### **How Video Players Use This**

1. **Player requests master playlist**: `GET {masterPlaylistUrl}`
2. **Player parses available options**: Qualities, audio tracks, subtitles
3. **Player selects appropriate stream**: Based on bandwidth/user preference
4. **Adaptive streaming**: Player switches quality based on network conditions

#### **Testing HLS Streaming**

```bash
# Test master playlist accessibility
curl -X GET "https://cdn.example.com/video/jjk/s1/e1/master.m3u8"

# Expected response: M3U8 playlist content (not JSON)
# Should return actual playlist with #EXTM3U header

# Test episode with streaming data
curl -X GET "http://0.0.0.0:5000/api/v1/episodes/ryomen-sukuna"

# Verify response contains:
# - masterPlaylistUrl: Full HLS playlist URL
# - availableQualities: Array for UI display
# - availableAudios: Array for UI display  
# - availableSubtitles: Array for UI display
```

#### **Important for Frontend Development**

- **Use `masterPlaylistUrl`** to initialize video players (Video.js, HLS.js, etc.)
- **Use metadata arrays** (`availableQualities`, `availableAudios`, `availableSubtitles`) for UI controls
- **Don't construct video URLs** from metadata - the master playlist handles everything

## Notes for Testing

1. **ObjectId Format**: MongoDB ObjectIds must be exactly 24 characters (hex string). Examples:
   - ✅ Valid: `688086ad678737fd86939b71` (24 chars)
   - ❌ Invalid: `688086ad678737fd86939b7` (23 chars)
   - ❌ Invalid: `invalid_id` (not hex/wrong length)

2. **Error Handling**: The API now properly handles invalid ObjectIds with `400 Bad Request` instead of `500 Internal Server Error`

3. **Replace ObjectIds**: Use actual ObjectIds from your database when testing episode and anime endpoints

4. **Check Database**: Ensure your MongoDB contains test data before running these tests

5. **Monitor Logs**: Watch the console output for:
   - Database connection status
   - Cache hit/miss patterns (`Cache hit for episodes:anime:...`)
   - Error messages for invalid ObjectIds

6. **Redis Connection**: Verify Redis is connected and working by checking cache hit/miss patterns

7. **URL Encoding**: Remember to URL encode special characters in search queries

## Automated Testing Script

You can create a simple test script to run all endpoints:

```bash
#!/bin/bash
BASE_URL="http://0.0.0.0:5000"

echo "Testing Health Endpoints..."
curl -X GET "$BASE_URL/"
curl -X GET "$BASE_URL/health"

echo "Testing Anime Endpoints..."
curl -X GET "$BASE_URL/api/v1/anime/"
curl -X GET "$BASE_URL/api/v1/anime/search/?q=action"

echo "Testing Episode Endpoints..."
curl -X GET "$BASE_URL/api/v1/episodes/trending"
```

## 🎯 **View Increment API**

### **Critical Analytics Endpoint**

**Endpoint:** `POST /api/v1/episodes/{episode_id}/view`

**Purpose:** Increment episode view count for analytics and trending algorithms

**Flow:**
1. **Validate ObjectId**: Ensures episode_id is valid 24-character hex
2. **Atomic Increment**: Uses MongoDB `$inc` for race-condition-safe updates
3. **Cache Invalidation**: Clears episode and trending caches
4. **Response**: Returns success/failure status

**Key Features:**
- **Atomic Operation**: No data corruption from concurrent requests
- **Smart Caching**: Invalidates related caches (episode + trending)
- **Error Handling**: Validates input and handles edge cases
- **Analytics Ready**: Powers trending and popularity features

**Example Test:**
```bash
# Valid episode
curl -X POST "https://your-api.replit.dev/api/v1/episodes/688086ae678737fd86939b7c/view"
# Response: {"message": "View count incremented"}

# Invalid episode
curl -X POST "https://your-api.replit.dev/api/v1/episodes/invalid_id/view"  
# Response: {"detail": "Episode not found"}