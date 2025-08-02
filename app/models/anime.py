from pydantic import BaseModel, Field
from typing import List, Optional, Dict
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

class Title(BaseModel):
    english: str
    japanese: str

class Season(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    seasonNumber: int
    title: str
    totalEpisodes: int

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class Anime(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    title: Title
    slug: str
    description: str
    genres: List[str]
    tags: List[str]
    type: str
    status: str
    releaseDate: datetime
    rating: float
    thumbnail: str
    coverImage: str
    seasons: List[Season]
    createdAt: datetime
    updatedAt: datetime

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}