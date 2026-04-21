from uuid import UUID
from datetime import datetime, date
from typing import List
from pydantic import BaseModel, Field

from src.reviews.schemas import ReviewModel
from src.tag.schemas import TagModel


class Book(BaseModel):
    uid: UUID
    title: str
    author: str
    publisher: str
    published_date: date
    page_count: int
    language: str
    created_at: datetime
    updated_at: datetime


class BookCreateModel(BaseModel):
    title: str
    author: str
    publisher: str
    published_date: date = Field(
        description="Publication date in YYYY-MM-DD format",
        example="2018-09-09"
    )
    page_count: int
    language: str

class BookDetailModel(Book):
    reviews: List[ReviewModel]
    tags : List[TagModel]

class BookUpdateModel(BaseModel):
    title: str
    author: str
    publisher: str
    page_count: int
    language: str
