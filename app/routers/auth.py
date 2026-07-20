from fastapi import APIRouter, status



from app.crud.auth import register_user
from app.schemas.registration import Registration

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED
)
async def register(user: Registration):
    return await register_user(user)