from pymongo.database import Database
from pymongo.errors import DuplicateKeyError
from bson import ObjectId
from app.models import HRContact
from app.utils.exceptions import NotFoundError, BadRequestError
from app.utils.email_service import validate_email
import logging
from typing import List, Optional

logger = logging.getLogger(__name__)

class HRContactService:
    """HR Contact service"""
    
    def __init__(self, db: Database):
        self.db = db
        self.collection = db.hr_contacts
        # Create index for faster queries
        self.collection.create_index("user_id")
    
    def create_contact(self, user_id: str, name: str, company: str, 
                      email: str, role: str = "", notes: str = "") -> dict:
        """Create new HR contact"""
        if not validate_email(email):
            raise BadRequestError("Invalid email format")
        
        contact_doc = HRContact.create(user_id, name, company, email, role, notes)
        result = self.collection.insert_one(contact_doc)
        contact_doc['_id'] = result.inserted_id
        logger.info(f"✓ HR contact created: {email}")
        return contact_doc
    
    def get_contact(self, contact_id: str, user_id: str) -> dict:
        """Get contact by ID (user verification)"""
        try:
            contact = self.collection.find_one({
                "_id": ObjectId(contact_id),
                "user_id": user_id
            })
        except:
            raise BadRequestError("Invalid contact ID")
        
        if not contact:
            raise NotFoundError("Contact not found")
        return contact
    
    def get_all_contacts(self, user_id: str, skip: int = 0, limit: int = 50) -> tuple:
        """Get all contacts for user with pagination"""
        contacts = list(self.collection.find(
            {"user_id": user_id}
        ).skip(skip).limit(limit))
        
        total = self.collection.count_documents({"user_id": user_id})
        return contacts, total
    
    def search_contacts(self, user_id: str, query: str) -> list:
        """Search contacts by name, email, or company"""
        contacts = list(self.collection.find({
            "user_id": user_id,
            "$or": [
                {"name": {"$regex": query, "$options": "i"}},
                {"email": {"$regex": query, "$options": "i"}},
                {"company": {"$regex": query, "$options": "i"}}
            ]
        }))
        return contacts
    
    def update_contact(self, contact_id: str, user_id: str, update_data: dict) -> dict:
        """Update contact"""
        # Validate email if provided
        if "email" in update_data and not validate_email(update_data["email"]):
            raise BadRequestError("Invalid email format")
        
        result = self.collection.update_one(
            {"_id": ObjectId(contact_id), "user_id": user_id},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise NotFoundError("Contact not found")
        
        return self.get_contact(contact_id, user_id)
    
    def delete_contact(self, contact_id: str, user_id: str) -> bool:
        """Delete contact"""
        result = self.collection.delete_one({
            "_id": ObjectId(contact_id),
            "user_id": user_id
        })
        return result.deleted_count > 0
    
    def bulk_create_contacts(self, user_id: str, contacts: List[dict]) -> dict:
        """Bulk create contacts from CSV"""
        success = 0
        failed = 0
        errors = []
        
        for contact in contacts:
            try:
                self.create_contact(
                    user_id,
                    contact.get("name", ""),
                    contact.get("company", ""),
                    contact.get("email", ""),
                    contact.get("role", ""),
                    contact.get("notes", "")
                )
                success += 1
            except Exception as e:
                failed += 1
                errors.append({
                    "email": contact.get("email"),
                    "error": str(e)
                })
        
        logger.info(f"✓ Bulk import: {success} success, {failed} failed")
        return {"success": success, "failed": failed, "errors": errors}
    
    def get_contacts_by_ids(self, user_id: str, contact_ids: List[str]) -> list:
        """Get multiple contacts by IDs"""
        try:
            oid_list = [ObjectId(cid) for cid in contact_ids]
        except:
            raise BadRequestError("Invalid contact IDs")
        
        contacts = list(self.collection.find({
            "_id": {"$in": oid_list},
            "user_id": user_id
        }))
        return contacts
