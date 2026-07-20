from fastapi import APIRouter
from app.schemas.login import LoginRequest
from app.crud.login import login_user

router = APIRouter()

@router.post("/login")
def login(data: LoginRequest):
    return login_user(data)