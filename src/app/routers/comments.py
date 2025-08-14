from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session, select

from ..database import get_session
from ..models import Post, Comment, User
from ..schemas import CommentCreate, CommentRead
from ..auth import get_current_user

router = APIRouter(prefix="/api/posts", tags=["Comments"])

@router.post("/{post_id}/comment", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
def add_comment(post_id: int, payload: CommentCreate, session: Session = Depends(get_session), user: User = Depends(get_current_user)):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    c = Comment(content=payload.content, author_id=user.id, post_id=post_id)
    session.add(c)
    session.commit()
    session.refresh(c)
    return c

@router.get("/{post_id}/comments", response_model=List[CommentRead])
def list_comments(post_id: int, session: Session = Depends(get_session)):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    comments = session.exec(select(Comment).where(Comment.post_id == post_id).order_by(Comment.created_at.desc())).all()
    return comments