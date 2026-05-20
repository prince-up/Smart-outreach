from fastapi import APIRouter, Depends, HTTPException, status, Request, Query, UploadFile, File
from app.database import get_database
from app.services.hr_service import HRContactService
from app.schemas.schemas import HRContactCreate, HRContactUpdate, HRContactResponse, HRContactBulkCreate
import csv
import io
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/hr-contacts", tags=["HR Contacts"])

@router.post("/", response_model=HRContactResponse, status_code=status.HTTP_201_CREATED)
async def create_contact(data: HRContactCreate, request: Request, db = Depends(get_database)):
    """Create new HR contact"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = HRContactService(db)
    contact = service.create_contact(
        user_id=user_id,
        name=data.name,
        company=data.company,
        email=data.email,
        role=data.role,
        notes=data.notes
    )
    
    return {
        "id": str(contact["_id"]),
        **{k: v for k, v in contact.items() if k != "_id"}
    }

@router.get("/")
async def get_contacts(
    request: Request,
    db = Depends(get_database),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100)
):
    """Get all HR contacts"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = HRContactService(db)
    contacts, total = service.get_all_contacts(user_id, skip, limit)
    
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "data": [
            {
                "id": str(c["_id"]),
                **{k: v for k, v in c.items() if k != "_id"}
            }
            for c in contacts
        ]
    }

@router.get("/search")
async def search_contacts(
    request: Request,
    db = Depends(get_database),
    q: str = Query(..., min_length=1)
):
    """Search HR contacts"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = HRContactService(db)
    contacts = service.search_contacts(user_id, q)
    
    return {
        "data": [
            {
                "id": str(c["_id"]),
                **{k: v for k, v in c.items() if k != "_id"}
            }
            for c in contacts
        ]
    }

@router.get("/{contact_id}", response_model=dict)
async def get_contact(contact_id: str, request: Request, db = Depends(get_database)):
    """Get specific HR contact"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = HRContactService(db)
    contact = service.get_contact(contact_id, user_id)
    
    return {
        "id": str(contact["_id"]),
        **{k: v for k, v in contact.items() if k != "_id"}
    }

@router.put("/{contact_id}")
async def update_contact(
    contact_id: str,
    data: HRContactUpdate,
    request: Request,
    db = Depends(get_database)
):
    """Update HR contact"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = HRContactService(db)
    update_data = data.dict(exclude_none=True)
    contact = service.update_contact(contact_id, user_id, update_data)
    
    return {
        "id": str(contact["_id"]),
        **{k: v for k, v in contact.items() if k != "_id"}
    }

@router.delete("/{contact_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_contact(contact_id: str, request: Request, db = Depends(get_database)):
    """Delete HR contact"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    service = HRContactService(db)
    if not service.delete_contact(contact_id, user_id):
        raise HTTPException(status_code=404, detail="Contact not found")
    
    return None

@router.post("/upload/csv")
async def upload_csv(request: Request, db = Depends(get_database), file: UploadFile = File(...)):
    """Upload HR contacts from CSV"""
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        content = await file.read()
        stream = io.StringIO(content.decode())
        csv_reader = csv.DictReader(stream)
        
        contacts = []
        for row in csv_reader:
            contacts.append({
                "name": row.get("name", ""),
                "company": row.get("company", ""),
                "email": row.get("email", ""),
                "role": row.get("role", ""),
                "notes": row.get("notes", "")
            })
        
        service = HRContactService(db)
        result = service.bulk_create_contacts(user_id, contacts)
        
        return {
            "message": "Contacts imported successfully",
            **result
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"CSV upload failed: {str(e)}")
