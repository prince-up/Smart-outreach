from pymongo import MongoClient
from pymongo.database import Database
from bson import ObjectId
from app.models import User
from app.utils.auth import get_password_hash, verify_password
from app.utils.exceptions import ConflictError, NotFoundError, BadRequestError
import logging

logger = logging.getLogger(__name__)

class UserService:
    """User service for database operations"""
    
    def __init__(self, db: Database):
        self.db = db
        self.collection = db.users
    
    def create_user(self, email: str, username: str, password: str) -> dict:
        """Create new user"""
        # Check if user exists
        if self.collection.find_one({"email": email}):
            raise ConflictError("Email already registered")
        
        if self.collection.find_one({"username": username}):
            raise ConflictError("Username already taken")
        
        # Create user document
        user_doc = User.create(email, username, get_password_hash(password))
        result = self.collection.insert_one(user_doc)
        
        user_doc['_id'] = result.inserted_id
        logger.info(f"✓ User created: {email}")
        return user_doc
    
    def get_user_by_email(self, email: str) -> dict:
        """Get user by email"""
        user = self.collection.find_one({"email": email})
        if not user:
            raise NotFoundError("User not found")
        return user
    
    def get_user_by_id(self, user_id: str) -> dict:
        """Get user by ID"""
        try:
            user = self.collection.find_one({"_id": ObjectId(user_id)})
        except:
            raise BadRequestError("Invalid user ID")
        
        if not user:
            raise NotFoundError("User not found")
        return user
    
    def verify_password(self, email: str, password: str) -> bool:
        """Verify user password"""
        user = self.get_user_by_email(email)
        return verify_password(password, user.get("password_hash", ""))
    
    def update_profile(self, user_id: str, profile_data: dict) -> dict:
        """Update user profile"""
        try:
            self.collection.update_one(
                {"_id": ObjectId(user_id)},
                {
                    "$set": {
                        "profile": profile_data,
                        "updated_at": MongoClient().admin.command('ping')
                    }
                }
            )
        except:
            pass
        
        self.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"profile": profile_data}}
        )
        return self.get_user_by_id(user_id)
    
    def update_settings(self, user_id: str, settings: dict) -> dict:
        """Update user settings"""
        self.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"settings": settings}}
        )
        return self.get_user_by_id(user_id)
    
    def delete_user(self, user_id: str) -> bool:
        """Delete user"""
        result = self.collection.delete_one({"_id": ObjectId(user_id)})
        return result.deleted_count > 0
