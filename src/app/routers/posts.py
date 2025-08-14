from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session, select

from ..database import get_session
from ..models import Post, Like
from ..schemas import PostCreate, PostRead, PostUpdate
from ..auth import get_current_user
from ..models import User

router = APIRouter(prefix="/api/posts", tags=["Posts"])

@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED)
def create_post(payload: PostCreate, session: Session = Depends(get_session), user: User = Depends(get_current_user)):
    post = Post(title=payload.title, content=payload.content, author_id=user.id)
    session.add(post)
    session.commit()
    session.refresh(post)
    return post

@router.get("", response_model=List[PostRead])
def list_posts(session: Session = Depends(get_session)):
    posts = session.exec(select(Post).order_by(Post.created_at.desc())).all()
    return posts

@router.get("/{post_id}", response_model=PostRead)
def get_post(post_id: int, session: Session = Depends(get_session)):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.put("/{post_id}", response_model=PostRead)
def update_post(post_id: int, payload: PostUpdate, session: Session = Depends(get_session), user: User = Depends(get_current_user)):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.author_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed to update this post")
    if payload.title is not None:
        post.title = payload.title
    if payload.content is not None:
        post.content = payload.content
    post.updated_at = datetime.utcnow()
    session.add(post)
    session.commit()
    session.refresh(post)
    return post

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, session: Session = Depends(get_session), user: User = Depends(get_current_user)):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.author_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed to delete this post")
    session.delete(post)
    session.commit()
    return

@router.post("/{post_id}/like", status_code=status.HTTP_201_CREATED)
def like_post(post_id: int, session: Session = Depends(get_session), user: User = Depends(get_current_user)):
    post = session.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    existing = session.exec(select(Like).where(Like.post_id == post_id, Like.user_id == user.id)).first()
    if existing:
        raise HTTPException(status_code=409, detail="You have already liked this post")
    like = Like(post_id=post_id, user_id=user.id)
    session.add(like)
    session.commit()
    return {"message": "Liked"}