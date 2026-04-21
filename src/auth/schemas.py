from typing import List
from pydantic import BaseModel, Field, EmailStr, field_validator
from datetime import datetime
from uuid import  UUID

from src.books.schema import BookCreateModel
from src.reviews.schemas import ReviewModel
class UserCreateModel(BaseModel):
    first_name: str = Field(max_length=25, min_length=3)
    last_name: str = Field(max_length=25, min_length=3)
    username: str = Field(max_length=8, min_length=3)
    email: EmailStr
    password: str = Field(min_length=6, max_length=20)

    @field_validator("email")
    @classmethod
    def check_email_length(cls, v):
        if len(v) > 40:
            raise ValueError("Email too long")
        return v

    model_config = {
        "json_schema_extra": {
            "example": {
                "first_name": "John",
                "last_name": "Doe",
                "username": "johndoe",
                "email": "johndoe123@co.com",
                "password": "testpass123",
            }
        }
    }


class UserModel(BaseModel):
    uid: UUID
    username: str
    email: str
    first_name: str
    last_name: str
    is_verified: bool
    password_hash: str = Field(exclude=True)
    created_at: datetime
    updated_at: datetime

class UserBooksModel(UserModel):
    books : List[BookCreateModel]
    reviews : List[ReviewModel] 

class UserLoginModel(BaseModel):
    email: EmailStr
    password: str 
    

class EmailModel(BaseModel):
    addresses : List[str]

