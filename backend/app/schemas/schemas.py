from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

# ============= AUTH SCHEMAS =============
class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserProfile(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    bio: Optional[str] = None
    resume_id: Optional[str] = None

class UserUpdate(BaseModel):
    username: Optional[str] = None
    profile: Optional[UserProfile] = None

class UserResponse(BaseModel):
    id: str = Field(alias="_id")
    username: str
    email: str
    profile: dict
    created_at: datetime

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

# ============= HR CONTACT SCHEMAS =============
class HRContactCreate(BaseModel):
    name: str = Field(..., min_length=1)
    company: str = Field(..., min_length=1)
    email: EmailStr
    role: Optional[str] = ""
    notes: Optional[str] = ""

class HRContactUpdate(BaseModel):
    name: Optional[str] = None
    company: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[str] = None
    notes: Optional[str] = None

class HRContactResponse(BaseModel):
    id: str = Field(alias="_id")
    name: str
    company: str
    email: str
    role: str
    notes: str
    status: str
    created_at: datetime

class HRContactBulkCreate(BaseModel):
    contacts: List[HRContactCreate]

# ============= RESUME SCHEMAS =============
class ResumeResponse(BaseModel):
    id: str = Field(alias="_id")
    filename: str
    file_path: str
    is_primary: bool
    created_at: datetime

# ============= EMAIL SCHEMAS =============
class EmailTemplate(BaseModel):
    subject: str = Field(..., min_length=5)
    body: str = Field(..., min_length=10)
    variables: List[str] = []

class SendEmailRequest(BaseModel):
    template: EmailTemplate
    hr_ids: List[str]
    resume_id: Optional[str] = None
    schedule_at: Optional[datetime] = None

class EmailLogResponse(BaseModel):
    id: str = Field(alias="_id")
    recipient_email: str
    recipient_name: str
    subject: str
    company: str
    status: str
    resume_attached: bool
    sent_at: Optional[datetime]
    created_at: datetime

# ============= TEMPLATE SCHEMAS =============
class EmailTemplateCreate(BaseModel):
    name: str = Field(..., min_length=1)
    subject: str = Field(..., min_length=5)
    body: str = Field(..., min_length=10)
    category: Optional[str] = "custom"

class EmailTemplateResponse(BaseModel):
    id: str = Field(alias="_id")
    name: str
    subject: str
    body: str
    category: str
    variables: List[str]
    created_at: datetime

# ============= CAMPAIGN SCHEMAS =============
class CampaignCreate(BaseModel):
    name: str = Field(..., min_length=1)
    template_id: str
    hr_ids: List[str]
    resume_id: Optional[str] = None

class CampaignResponse(BaseModel):
    id: str = Field(alias="_id")
    name: str
    status: str
    total_emails: int
    sent_emails: int
    failed_emails: int
    created_at: datetime

# ============= AI GENERATOR SCHEMAS =============
class GenerateEmailRequest(BaseModel):
    role: str = Field(..., min_length=1)  # internship, sde, cold_outreach
    tone: Optional[str] = "professional"  # professional, friendly, confident
    company_name: Optional[str] = None
    extra_info: Optional[str] = None

class GenerateEmailResponse(BaseModel):
    subject: str
    body: str

# ============= ANALYTICS SCHEMAS =============
class AnalyticsResponse(BaseModel):
    total_emails_sent: int
    successful_emails: int
    failed_emails: int
    pending_emails: int
    success_rate: float
    daily_stats: List[dict]
    company_wise_stats: List[dict]
    recent_activities: List[dict]

# ============= SETTINGS SCHEMAS =============
class UserSettings(BaseModel):
    email_delay: int = Field(default=5, ge=1, le=60)
    daily_limit: int = Field(default=100, ge=1)
    dark_mode: bool = True

class UserSettingsUpdate(BaseModel):
    email_delay: Optional[int] = None
    daily_limit: Optional[int] = None
    dark_mode: Optional[bool] = None
