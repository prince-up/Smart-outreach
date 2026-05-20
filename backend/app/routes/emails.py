from fastapi import APIRouter, Depends, HTTPException, status, Request, Query, BackgroundTasks
from app.database import get_database
from app.services.email_service import EmailService as EmailServiceDB
from app.utils.email_service import EmailService, personalize_email
from app.services.hr_service import HRContactService
from app.schemas.schemas import EmailTemplate, SendEmailRequest, GenerateEmailRequest, GenerateEmailResponse
from typing import Optional
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/emails", tags=["Emails"])

@router.post("/send")
async def send_emails(
    data: SendEmailRequest,
    request: Request,
    db = Depends(get_database),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    """Send bulk emails"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        email_service_db = EmailServiceDB(db)
        hr_service = HRContactService(db)
        
        # Get HR contacts
        contacts = hr_service.get_contacts_by_ids(user_id, data.hr_ids)
        
        if not contacts:
            raise HTTPException(status_code=400, detail="No contacts found")
        
        # Create logs and prepare emails
        email_logs = []
        for contact in contacts:
            personalized_body = personalize_email(data.template.body, {
                "name": contact.get("name", ""),
                "company": contact.get("company", ""),
                "role": contact.get("role", "")
            })
            
            log = email_service_db.create_email_log(
                user_id=user_id,
                recipient_email=contact["email"],
                recipient_name=contact.get("name", ""),
                subject=data.template.subject,
                company=contact.get("company", ""),
                status="pending",
                resume_attached=bool(data.resume_id)
            )
            email_logs.append({
                "log_id": str(log["_id"]),
                "email": contact["email"],
                "name": contact.get("name", ""),
                "subject": data.template.subject,
                "body": personalized_body
            })
        
        # Send emails in background
        background_tasks.add_task(
            _send_batch_emails,
            email_logs=email_logs,
            db=db,
            delay=5
        )
        
        return {
            "message": "Emails queued for sending",
            "total_queued": len(email_logs),
            "log_ids": [log["log_id"] for log in email_logs]
        }
    except Exception as e:
        logger.error(f"Error sending emails: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

async def _send_batch_emails(email_logs: list, db, delay: int = 5):
    """Background task to send batch emails"""
    email_service_db = EmailServiceDB(db)
    
    for log in email_logs:
        try:
            success, message = await EmailService.send_email(
                to_email=log["email"],
                to_name=log["name"],
                subject=log["subject"],
                body=log["body"],
                delay=delay
            )
            
            status = "sent" if success else "failed"
            email_service_db.update_email_status(
                log["log_id"],
                status,
                "" if success else message
            )
        except Exception as e:
            logger.error(f"Error in batch send: {str(e)}")
            email_service_db.update_email_status(log["log_id"], "failed", str(e))

@router.get("/logs")
async def get_email_logs(
    request: Request,
    db = Depends(get_database),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100)
):
    """Get email logs"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = EmailServiceDB(db)
    logs, total = service.get_user_email_logs(user_id, skip, limit)
    
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": [
            {
                "id": str(log["_id"]),
                **{k: v for k, v in log.items() if k != "_id"}
            }
            for log in logs
        ]
    }

@router.get("/analytics")
async def get_analytics(request: Request, db = Depends(get_database)):
    """Get email analytics"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = EmailServiceDB(db)
    analytics = service.get_email_analytics(user_id)
    
    return analytics

@router.get("/templates/default")
async def get_default_templates():
    """Get default email templates"""
    service = EmailServiceDB(None)
    templates = service.get_default_templates()
    
    return {"data": templates}

@router.post("/generate")
async def generate_email(data: GenerateEmailRequest) -> GenerateEmailResponse:
    """Generate email using AI (placeholder)"""
    # This is a placeholder for AI integration
    # In production, integrate with Gemini or OpenAI
    
    templates = {
        "internship": {
            "subject": f"Application for {{{{role}}}} Internship at {{{{company}}}}",
            "body": f"""<p>Hi {{{{name}}}},</p>
<p>I am a B.Tech 3rd year student interested in the {{{{role}}}} internship position at {{{{company}}}}.</p>
<p>I have strong knowledge in {data.extra_info or 'full-stack development'}.</p>
<p>I have attached my resume for your review. Looking forward to hearing from you.</p>
<p>Best regards</p>"""
        },
        "sde": {
            "subject": "SDE Opportunity Discussion at {{{{company}}}}",
            "body": f"""<p>Hi {{{{name}}}},</p>
<p>I am interested in SDE positions at {{{{company}}}}.  I have expertise in {data.extra_info or 'modern tech stack'}.</p>
<p>I believe I can contribute valuable skills to your team.</p>
<p>Please find my resume attached.</p>
<p>Best regards</p>"""
        },
        "cold_outreach": {
            "subject": "Lets Connect - {{{{role}}}} at {{{{company}}}}",
            "body": f"""<p>Hi {{{{name}}}},</p>
<p>I hope this email finds you well. I am reaching out as a {{{{role}}}} professional interested in opportunities at {{{{company}}}}.</p>
<p>{data.extra_info or 'I believe my skills align well with your organizations mission.'}</p>
<p>I have attached my resume for your consideration.</p>
<p>Best regards</p>"""
        }
    }
    
    template = templates.get(data.role, templates["cold_outreach"])
    
    return {
        "subject": template["subject"],
        "body": template["body"]
    }
