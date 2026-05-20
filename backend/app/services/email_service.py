from pymongo.database import Database
from bson import ObjectId
from app.models import EmailLog, EmailTemplate, EmailStatus
from app.utils.exceptions import NotFoundError, BadRequestError
import logging
from typing import List
from datetime import datetime

logger = logging.getLogger(__name__)

class EmailService:
    """Email service for logs and templates"""
    
    def __init__(self, db: Database):
        self.db = db
        self.email_logs = db.email_logs
        self.templates = db.email_templates
        self.email_logs.create_index("user_id")
        self.templates.create_index("user_id")
    
    # ============= EMAIL LOG OPERATIONS =============
    def create_email_log(self, user_id: str, recipient_email: str, recipient_name: str,
                        subject: str, company: str, status: str = EmailStatus.PENDING,
                        resume_attached: bool = False) -> dict:
        """Create email log entry"""
        log_doc = EmailLog.create(
            user_id, recipient_email, recipient_name, subject, 
            company, status, resume_attached
        )
        result = self.email_logs.insert_one(log_doc)
        log_doc['_id'] = result.inserted_id
        return log_doc
    
    def update_email_status(self, log_id: str, status: str, error_message: str = "") -> dict:
        """Update email delivery status"""
        update_data = {
            "status": status,
            "updated_at": datetime.utcnow()
        }
        
        if status == EmailStatus.SENT:
            update_data["sent_at"] = datetime.utcnow()
        
        if error_message:
            update_data["error_message"] = error_message
        
        result = self.email_logs.update_one(
            {"_id": ObjectId(log_id)},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise NotFoundError("Email log not found")
        
        return self.get_email_log(log_id)
    
    def get_email_log(self, log_id: str) -> dict:
        """Get email log by ID"""
        try:
            log = self.email_logs.find_one({"_id": ObjectId(log_id)})
        except:
            raise BadRequestError("Invalid log ID")
        
        if not log:
            raise NotFoundError("Email log not found")
        return log
    
    def get_user_email_logs(self, user_id: str, skip: int = 0, limit: int = 50) -> tuple:
        """Get all email logs for user"""
        logs = list(self.email_logs.find(
            {"user_id": user_id}
        ).sort("created_at", -1).skip(skip).limit(limit))
        
        total = self.email_logs.count_documents({"user_id": user_id})
        return logs, total
    
    def get_email_analytics(self, user_id: str) -> dict:
        """Get email analytics for user"""
        logs = list(self.email_logs.find({"user_id": user_id}))
        
        total = len(logs)
        sent = sum(1 for log in logs if log["status"] == EmailStatus.SENT)
        failed = sum(1 for log in logs if log["status"] == EmailStatus.FAILED)
        pending = sum(1 for log in logs if log["status"] == EmailStatus.PENDING)
        
        success_rate = (sent / total * 100) if total > 0 else 0
        
        return {
            "total_emails": total,
            "sent": sent,
            "failed": failed,
            "pending": pending,
            "success_rate": round(success_rate, 2)
        }
    
    # ============= EMAIL TEMPLATE OPERATIONS =============
    def create_template(self, user_id: str, name: str, subject: str, 
                       body: str, category: str = "custom") -> dict:
        """Create email template"""
        template_doc = EmailTemplate.create(user_id, name, subject, body, category)
        result = self.templates.insert_one(template_doc)
        template_doc['_id'] = result.inserted_id
        logger.info(f"✓ Template created: {name}")
        return template_doc
    
    def get_template(self, template_id: str, user_id: str) -> dict:
        """Get template by ID"""
        try:
            template = self.templates.find_one({
                "_id": ObjectId(template_id),
                "user_id": user_id
            })
        except:
            raise BadRequestError("Invalid template ID")
        
        if not template:
            raise NotFoundError("Template not found")
        return template
    
    def get_all_templates(self, user_id: str) -> list:
        """Get all templates for user"""
        templates = list(self.templates.find({"user_id": user_id}))
        return templates
    
    def update_template(self, template_id: str, user_id: str, update_data: dict) -> dict:
        """Update template"""
        result = self.templates.update_one(
            {"_id": ObjectId(template_id), "user_id": user_id},
            {"$set": update_data}
        )
        
        if result.matched_count == 0:
            raise NotFoundError("Template not found")
        
        return self.get_template(template_id, user_id)
    
    def delete_template(self, template_id: str, user_id: str) -> bool:
        """Delete template"""
        result = self.templates.delete_one({
            "_id": ObjectId(template_id),
            "user_id": user_id
        })
        return result.deleted_count > 0
    
    def get_default_templates(self) -> list:
        """Get default templates for all users"""
        templates = [
            {
                "name": "Internship Outreach",
                "category": "internship",
                "subject": "Interested in {{role}} Internship at {{company}}",
                "body": """<p>Hi {{name}},</p>
<p>I am interested in the {{role}} internship position at {{company}}. I am a B.Tech 3rd year student with strong knowledge in full-stack development.</p>
<p>I have attached my resume for your reference. I would be happy to discuss how I can contribute to your team.</p>
<p>Best regards</p>"""
            },
            {
                "name": "SDE Position Cold Outreach",
                "category": "sde",
                "subject": "SDE Opportunity Discussion - {{name}}",
                "body": """<p>Hi {{name}},</p>
<p>I am reaching out to express my interest in SDE positions at {{company}}. As a developer with experience in modern tech stack, I believe I can add value to your team.</p>
<p>I have attached my resume for your review. Would love to discuss potential opportunities.</p>
<p>Best regards</p>"""
            },
            {
                "name": "Generic Cold Outreach",
                "category": "cold_outreach",
                "subject": "Let's Connect - {{name}} from {{company}}",
                "body": """<p>Hi {{name}},</p>
<p>I hope this email finds you well. I am {{role}} seeking opportunities in your organization.</p>
<p>I believe my skills align well with {{company}}'s mission and culture. I have attached my resume for your consideration.</p>
<p>Would appreciate your feedback.</p>
<p>Best regards</p>"""
            }
        ]
        return templates
