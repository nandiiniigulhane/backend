from fastapi import APIRouter, HTTPException

from schemas.user import UserLogin, UserSignup, TokenResponse
from schemas.common import MessageResponse

from services.auth_service import register_user, authenticate_user

from core.security import create_access_token

router = APIRouter()


@router.post("/signup", response_model=MessageResponse)
async def signup(user: UserSignup) -> MessageResponse:
    created_user = await register_user(email=user.email, password=user.password)
    if not created_user:
        raise HTTPException(status_code=400, detail="User Already Exists")

    return MessageResponse(message="User created Successfully")


@router.post("/login", response_model=TokenResponse)
async def login(user: UserLogin) -> TokenResponse:
    authenticated_user = await authenticate_user(
        email=user.email, password=user.password
    )
    if not authenticated_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": str(authenticated_user.id)})

    return TokenResponse(access_token=token, token_type="bearer")
