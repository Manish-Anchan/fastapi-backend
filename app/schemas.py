from pydantic import BaseModel, EmailStr
from datetime  import datetime
from typing import Optional, Literal


class PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True
    
class UserResponse(BaseModel):
    id: int
    email: EmailStr        
    created_at: datetime


class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime
    owner_id: int
    owner: UserResponse

class PostVoteResponse(BaseModel):
    post: PostResponse
    votes: int


class User(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None


class Vote(BaseModel):
    post_id: int
    dir: Literal[0, 1]