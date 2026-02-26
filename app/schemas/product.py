from pydantic import BaseModel
from decimal import Decimal
from typing import Optional


class ProductCreate(BaseModel):
    name: str
    category: Optional[str] = None
    sku: str
    price: Decimal
    inventory: Optional[int] = 0
    is_active: Optional[bool] = True


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    sku: Optional[str] = None
    price: Optional[Decimal] = None
    inventory: Optional[int] = None
    is_active: Optional[bool] = None


class ProductResponse(BaseModel):
    id: int
    name: str
    category: Optional[str]
    sku: str
    price: Decimal
    inventory: int
    is_active: bool

    model_config = {"from_attributes": True}
