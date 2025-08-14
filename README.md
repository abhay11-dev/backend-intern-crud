# backend-intern-crud

FastAPI Blog CRUD with JWT Auth, Like & Comment.

## Features
- FastAPI project from scratch (no boilerplate).
- CRUD for posts (`/api/posts`).
- Like (`POST /api/posts/{id}/like`) with duplicate-like protection.
- Comment (`POST /api/posts/{id}/comment`, `GET /api/posts/{id}/comments`).
- JWT authentication protects all write operations (create/update/delete/like/comment).
- SQLite via SQLModel; automatic table creation on startup.
- Postman collection included at repo root: `LawVriksh_Blog_CRUD.postman_collection.json`.

## Project Structure
```
backend-intern-crud/
├─ README.md
├─ requirements.txt
├─ LawVriksh_Blog_CRUD.postman_collection.json
└─ src/
   └─ app/
      ├─ __init__.py
      ├─ main.py
      ├─ database.py
      ├─ models.py
      ├─ schemas.py
      ├─ auth.py
      └─ routers/
         ├─ __init__.py
         ├─ posts.py
         └─ comments.py
```

## Setup

```bash
python -m venv .venv
# Windows
. .venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

## Run
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
App will create `blog.db` in the working directory on first run.

## Quickstart (via cURL)
1) Sign up a user
```bash
curl -X POST http://localhost:8000/api/auth/signup -H "Content-Type: application/json" -d '{"username":"alice","password":"secret"}'
```

2) Login to get token
```bash
curl -X POST http://localhost:8000/api/auth/login -H "Content-Type: application/json" -d '{"username":"alice","password":"secret"}'
```
Copy `access_token` value from response.

3) Create a post (authorized)
```bash
curl -X POST http://localhost:8000/api/posts -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" -d '{"title":"Hello","content":"First post!"}'
```

4) Like the post
```bash
curl -X POST http://localhost:8000/api/posts/1/like -H "Authorization: Bearer <TOKEN>"
```

5) Comment on the post
```bash
curl -X POST http://localhost:8000/api/posts/1/comment -H "Authorization: Bearer <TOKEN>" -H "Content-Type: application/json" -d '{"content":"Nice!"}'
```

## Environment
Defaults are embedded in code for simplicity. Override with env vars:
- `SECRET_KEY` (default: dev-insecure-key)
- `ACCESS_TOKEN_EXPIRE_MINUTES` (default: 60)

## Notes
- Write operations require Authorization header with `Bearer <token>`.
- Users can like a post at most once; duplicate attempts return HTTP 409.
- Deleting a post cascades to likes and comments.