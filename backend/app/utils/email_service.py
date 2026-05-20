import smtplib
import asyncio
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import logging
from datetime import datetime, timedelta
import random
from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

class EmailService:
    """Email sending service using SMTP"""
    
    @staticmethod
    def create_message(to_email: str, to_name: str, subject: str, body: str, 
                      resume_path: str = None) -> MIMEMultipart:
        """Create email message with optional attachment"""
        msg = MIMEMultipart('alternative')
        msg['From'] = f"{settings.EMAIL_FROM_NAME} <{settings.EMAIL_USERNAME}>"
        msg['To'] = to_email
        msg['Subject'] = subject
        
        # Add HTML body
        html_part = MIMEText(body, 'html')
        msg.attach(html_part)
        
        # Add resume if provided
        if resume_path and os.path.exists(resume_path):
            try:
                with open(resume_path, 'rb') as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename= {os.path.basename(resume_path)}')
                msg.attach(part)
            except Exception as e:
                logger.error(f"Error attaching resume: {str(e)}")
        
        return msg
    
    @staticmethod
    async def send_email(to_email: str, to_name: str, subject: str, body: str, 
                        resume_path: str = None, delay: int = 0) -> tuple[bool, str]:
        """Send email with random delay for avoiding spam"""
        try:
            # Random delay between 0 and specified delay
            if delay > 0:
                random_delay = random.uniform(0, delay)
                await asyncio.sleep(random_delay)
            
            msg = EmailService.create_message(to_email, to_name, subject, body, resume_path)
            
            # Send email synchronously in executor
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, EmailService._send_smtp, msg)
            
            logger.info(f"✓ Email sent to {to_email}")
            return True, "Email sent successfully"
            
        except smtplib.SMTPAuthenticationError:
            error = "SMTP authentication failed. Check credentials."
            logger.error(error)
            return False, error
        except Exception as e:
            error = f"Failed to send email: {str(e)}"
            logger.error(error)
            return False, error
    
    @staticmethod
    def _send_smtp(msg: MIMEMultipart) -> None:
        """Send email via SMTP (runs in executor)"""
        try:
            server = smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT)
            server.starttls()
            server.login(settings.EMAIL_USERNAME, settings.EMAIL_PASSWORD)
            
            # Extract recipient from message
            to_email = msg['To']
            server.send_message(msg)
            server.quit()
        except Exception as e:
            logger.error(f"SMTP Error: {str(e)}")
            raise
    
    @staticmethod
    def send_batch_emails(recipients: list, subject: str, body: str, 
                         delay_between: int = 5, resume_path: str = None) -> dict:
        """Send batch emails with delays"""
        async def batch_send():
            results = {"sent": 0, "failed": 0, "details": []}
            
            for idx, recipient in enumerate(recipients):
                success, message = await EmailService.send_email(
                    to_email=recipient['email'],
                    to_name=recipient['name'],
                    subject=subject,
                    body=body,
                    resume_path=resume_path,
                    delay=delay_between
                )
                
                if success:
                    results["sent"] += 1
                else:
                    results["failed"] += 1
                
                results["details"].append({
                    "email": recipient['email'],
                    "status": "sent" if success else "failed",
                    "message": message
                })
            
            return results
        
        # Run async function
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return loop.run_until_complete(batch_send())
        finally:
            loop.close()


def personalize_email(body: str, recipient: dict) -> str:
    """Replace variables in email body"""
    personalized = body
    personalized = personalized.replace("{{name}}", recipient.get("name", ""))
    personalized = personalized.replace("{{company}}", recipient.get("company", ""))
    personalized = personalized.replace("{{role}}", recipient.get("role", ""))
    return personalized


def validate_email(email: str) -> bool:
    """Basic email validation"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
