from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_db
from app.modules.user.schemas import UserCreate, UserLogin, UserOut, TokenResponse
from app.modules.user.service import UserService

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post(
    "/signup", 
    response_model=UserOut,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Create a new user account with email and password",
    response_description="The created user information"
)
async def signup(user: UserCreate, db: AsyncSession = Depends(get_db)):
    """
    Register a new user account.
    
    - **email**: Valid email address
    - **password**: Password with minimum 6 characters
    
    Returns the created user information without the password.
    """
    try:
        return await UserService.create(db, user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post(
    "/login",
    response_model=TokenResponse,
    summary="User login",
    description="Authenticate user and return access token",
    response_description="JWT access token for authenticated requests"
)
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    Authenticate user and return JWT token.
    
    - **email**: User's email address
    - **password**: User's password
    
    Returns a JWT access token that can be used for authenticated requests.
    """
    token = await UserService.verify_user(db, user)
    return TokenResponse(access_token=token, token_type="bearer")
