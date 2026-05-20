from datetime import datetime
from typing import Optional, List
from enum import Enum

class EmailStatus(str, Enum):
    PENDING = "pending"
    SENT = "sent"
    FAILED = "failed"
    SCHEDULED = "scheduled"

class User:
    """User model"""
    @staticmethod
    def create(email: str, username: str, password_hash: str):
        return {
            "email": email,
            "username": username,
            "password_hash": password_hash,
            "profile": {
                "first_name": "",
                "last_name": "",
                "phone": "",
                "bio": "",
                "resume_id": None
            },
            "settings": {
                "email_delay": 5,
                "daily_limit": 100,
                "dark_mode": True
            },
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "is_active": True
        }

class HRContact:
    """HR Contact model"""
    @staticmethod
    def create(user_id: str, name: str, company: str, email: str, role: str = "", notes: str = ""):
        return {
            "user_id": user_id,
            "name": name,
            "company": company,
            "email": email,
            "role": role,
            "notes": notes,
            "status": "active",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

class Resume:
    """Resume model"""
    @staticmethod
    def create(user_id: str, filename: str, file_path: str, is_primary: bool = False):
        return {
            "user_id": user_id,
            "filename": filename,
            "file_path": file_path,
            "is_primary": is_primary,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

class EmailLog:
    """Email log model"""
    @staticmethod
    def create(user_id: str, recipient_email: str, recipient_name: str, 
               subject: str, company: str, status: str = EmailStatus.PENDING, 
               resume_attached: bool = False, error_message: str = ""):
        return {
            "user_id": user_id,
            "recipient_email": recipient_email,
            "recipient_name": recipient_name,
            "subject": subject,
            "company": company,
            "status": status,
            "resume_attached": resume_attached,
            "error_message": error_message,
            "opened": False,
            "replied": False,
            "clicked": False,
            "sent_at": None,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

class EmailTemplate:
    """Email template model"""
    @staticmethod
    def create(user_id: str, name: str, subject: str, body: str, category: str = "custom"):
        return {
            "user_id": user_id,
            "name": name,
            "subject": subject,
            "body": body,
            "category": category,  # custom, internship, sde, cold_outreach
            "variables": ["{{name}}", "{{company}}", "{{role}}"],
            "is_default": False,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

class Campaign:
    """Email campaign model"""
    @staticmethod
    def create(user_id: str, name: str, template_id: str, hr_ids: List[str], 
               resume_id: str = "", scheduled_at: Optional[datetime] = None):
        return {
            "user_id": user_id,
            "name": name,
            "template_id": template_id,
            "hr_ids": hr_ids,
            "resume_id": resume_id,
            "status": "draft",  # draft, scheduled, in_progress, completed
            "total_emails": len(hr_ids),
            "sent_emails": 0,
            "failed_emails": 0,
            "scheduled_at": scheduled_at,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
