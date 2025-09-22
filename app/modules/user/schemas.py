from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    """Schema for user registration"""
    email: EmailStr = Field(..., description="User's email address", example="user@example.com")
    password: str = Field(..., min_length=6, description="User's password (minimum 6 characters)", example="password123")

class UserLogin(BaseModel):
    """Schema for user login"""
    email: EmailStr = Field(..., description="User's email address", example="user@example.com")
    password: str = Field(..., description="User's password", example="password123")

class UserOut(BaseModel):
    """Schema for user response"""
    id: int = Field(..., description="User's unique identifier", example=1)
    email: EmailStr = Field(..., description="User's email address", example="user@example.com")

    class Config:
        from_attributes = True

class TokenResponse(BaseModel):
    """Schema for authentication token response"""
    access_token: str = Field(..., description="JWT access token", example="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...")
    token_type: str = Field(..., description="Token type", example="bearer") 