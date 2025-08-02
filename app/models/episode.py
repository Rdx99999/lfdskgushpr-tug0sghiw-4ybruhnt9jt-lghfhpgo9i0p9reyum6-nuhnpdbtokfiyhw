
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v, handler=None):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_core_schema__(cls, source_type, handler):
        from pydantic_core import core_schema
        return core_schema.with_info_plain_validator_function(cls.validate)

class Episode(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    animeId: PyObjectId
    seasonNumber: int
    slug: str
    episodeNumber: int
    order: int
    title: str
    description: str
    episodeType: str = "main"
    durationSeconds: int
    thumbnail: str
    masterPlaylistUrl: Optional[str] = None
    availableQualities: List[str]
    availableAudios: List[str]
    availableSubtitles: List[str]
    viewCount: int = 0
    createdAt: datetime
    updatedAt: datetime

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}
