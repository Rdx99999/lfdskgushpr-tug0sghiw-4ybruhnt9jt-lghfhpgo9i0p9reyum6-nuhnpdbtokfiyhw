
import motor.motor_asyncio
from app.config import settings

# Initialize MongoDB client
client = motor.motor_asyncio.AsyncIOMotorClient(settings.MONGO_URI)
database = client.anime_management

# Collection references
anime_collection = database.animes
episode_collection = database.episodes

async def init_database():
    """Initialize database connection and verify connectivity"""
    try:
        await client.admin.command('ping')
        print("MongoDB connection successful")
    except Exception as e:
        print(f"MongoDB connection failed: {e}")
        raise

async def close_database():
    """Close database connection"""
    client.close()
