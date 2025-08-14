from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select

from .database import init_db, get_session
from .models import User
from .schemas import UserCreate, UserRead, Token
from .auth import get_password_hash, verify_password, create_access_token
from .routers import posts, comments

app = FastAPI(title="LawVriksh Blog CRUD", version="1.0.0")

@app.on_event("startup")
def on_startup():
    init_db()

# --- Auth endpoints ---
@app.post("/api/auth*/signup", response_model=UserRead, status_code=status.HTTP_201_CREATED, tags=["Auth"])
def signup(payload: UserCreate, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.username == payload.username)).first()
    if existing:
        raise HTTPException(status_code=409, detail="Username already exists")
    user = User(username=payload.username, hashed_password=get_password_hash(payload.password))
    session.add(user)
    session.commit()
    session.refresh(user)
    return UserRead(id=user.id, username=user.username)

@app.post("/api/auth/login", response_model=Token, tags=["Auth"])
def login(form_data: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.username == form_data.username)).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    token = create_access_token({"sub": user.username})
    return Token(access_token=token)

# Routers
app.include_router(posts.router)
app.include_router(comments.router)

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok"}