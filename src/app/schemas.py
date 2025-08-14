from typing import Optional, List
from datetime import datetime
from sqlmodel import SQLModel

# Auth
class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"

class UserCreate(SQLModel):
    username: str
    password: str

class UserRead(SQLModel):
    id: int
    username: str

# Posts
class PostBase(SQLModel):
    title: str
    content: str

class PostCreate(PostBase):
    pass

class PostUpdate(SQLModel):
    title: Optional[str] = None
    content: Optional[str] = None

class PostRead(PostBase):
    id: int
    created_at: datetime
    updated_at: datetime
    author_id: int

# Comments
class CommentCreate(SQLModel):
    content: str

class CommentRead(SQLModel):
    id: int
    content: str
    created_at: datetime
    author_id: int
    post_id: int