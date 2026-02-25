"""
FastAPI Server
- POST /users  → create a user (MCP will call this)
- GET  /users  → list all users (view in Swagger UI)
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="MCP → FastAPI Demo",
    description="Send requests via MCP tool, view results here in Swagger UI",
    version="1.0.0"
)

# In-memory storage (acts like a simple DB)
users_db: list[dict] = []
counter = {"id": 1}


# ── Schema ────────────────────────────────────────────────────────
class UserCreate(BaseModel):
    name: str
    email: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str


# ── Routes ────────────────────────────────────────────────────────
@app.post("/users", response_model=UserResponse, status_code=201, tags=["Users"])
def create_user(user: UserCreate):
    """Create a new user. MCP tool will call this endpoint."""
    new_user = {
        "id": counter["id"],
        "name": user.name,
        "email": user.email
    }
    users_db.append(new_user)
    counter["id"] += 1
    return new_user


@app.get("/users", response_model=list[UserResponse], tags=["Users"])
def get_users():
    """Get all users. View this in Swagger UI after sending via MCP."""
    return users_db


@app.get("/users/{user_id}", response_model=UserResponse, tags=["Users"])
def get_user(user_id: int):
    """Get a single user by ID."""
    for user in users_db:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@app.delete("/users/{user_id}", tags=["Users"])
def delete_user(user_id: int):
    """Delete a user by ID."""
    for i, user in enumerate(users_db):
        if user["id"] == user_id:
            users_db.pop(i)
            return {"message": f"User {user_id} deleted"}
    raise HTTPException(status_code=404, detail="User not found")


@app.get("/", tags=["Info"])
def root():
    return {"message": "API is running! Visit /docs for Swagger UI"}