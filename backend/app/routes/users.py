from fastapi import APIRouter, Depends, HTTPException, status, Request
from app.database import get_database
from app.services.user_service import UserService
from app.schemas.schemas import UserUpdate, UserSettingsUpdate
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/users", tags=["Users"])

@router.get("/profile")
async def get_profile(request: Request, db = Depends(get_database)):
    """Get user profile"""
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
        "settings": user.get("settings", {}),
        "created_at": user["created_at"]
    }

@router.put("/profile")
async def update_profile(data: UserUpdate, request: Request, db = Depends(get_database)):
    """Update user profile"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    user_service = UserService(db)
    
    if data.profile:
        user = user_service.update_profile(user_id, data.profile.dict(exclude_none=True))
    else:
        user = user_service.get_user_by_id(user_id)
    
    return {
        "message": "Profile updated successfully",
        "profile": user["profile"]
    }

@router.put("/settings")
async def update_settings(data: UserSettingsUpdate, request: Request, db = Depends(get_database)):
    """Update user settings"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    user_service = UserService(db)
    update_data = data.dict(exclude_none=True)
    
    if update_data:
        user = user_service.update_settings(user_id, update_data)
    else:
        user = user_service.get_user_by_id(user_id)
    
    return {
        "message": "Settings updated successfully",
        "settings": user.get("settings", {})
    }

@router.get("/settings")
async def get_settings(request: Request, db = Depends(get_database)):
    """Get user settings"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    user_service = UserService(db)
    user = user_service.get_user_by_id(user_id)
    
    return user.get("settings", {})
