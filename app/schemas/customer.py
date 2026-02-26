from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    address: Optional[str] = None
    status: Optional[str] = "active"


class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    address: Optional[str] = None
    status: Optional[str] = None


class CustomerResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    address: Optional[str]
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
