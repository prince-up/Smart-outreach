from fastapi import APIRouter, Depends, status, Request, HTTPException
from datetime import timedelta
from app.database import get_database
from app.services.user_service import UserService
from app.schemas.schemas import (
    UserRegister, UserLogin, UserResponse, TokenResponse, UserUpdate
)
from app.utils.auth import AuthService
from app.utils.exceptions import UnauthorizedError, ConflictError
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/auth", tags=["Authentication"])

@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister, db = Depends(get_database)):
    """Register new user"""
    try:
        user_service = UserService(db)
        user = user_service.create_user(
            email=user_data.email,
            username=user_data.username,
            password=user_data.password
        )
        
        # Create access token
        access_token = AuthService.create_access_token(
            data={"sub": str(user["_id"])},
            expires_delta=timedelta(minutes=30)
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": str(user["_id"]),
                "username": user["username"],
                "email": user["email"],
                "profile": user["profile"],
                "created_at": user["created_at"]
            }
        }
    except ConflictError as e:
        raise HTTPException(status_code=409, detail=str(e.message))

@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin, db = Depends(get_database)):
    """Login user"""
    try:
        user_service = UserService(db)
        
        # Verify credentials
        if not user_service.verify_password(credentials.email, credentials.password):
            raise UnauthorizedError("Invalid email or password")
        
        user = user_service.get_user_by_email(credentials.email)
        
        # Create access token
        access_token = AuthService.create_access_token(
            data={"sub": str(user["_id"])},
            expires_delta=timedelta(minutes=30)
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": str(user["_id"]),
                "username": user["username"],
                "email": user["email"],
                "profile": user["profile"],
                "created_at": user["created_at"]
            }
        }
    except UnauthorizedError as e:
        raise HTTPException(status_code=401, detail=e.message)

@router.post("/logout", status_code=status.HTTP_200_OK)
async def logout():
    """Logout user"""
    return {"message": "Logged out successfully"}

@router.get("/me", response_model=UserResponse)
async def get_current_user(request: Request, db = Depends(get_database)):
    """Get current logged-in user"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    user_service = UserService(db)
    user = user_service.get_user_by_id(user_id)
    
    return {
        "id": str(user["_id"]),
        "username": user["username"],
        "email": user["email"],
        "profile": user["profile"],
        "created_at": user["created_at"]
    }
