from pydantic import BaseModel
from decimal import Decimal
from typing import Optional


class OrderItemCreate(BaseModel):
    quantity: int = 1
    price_at_purchase: Decimal


class OrderItemUpdate(BaseModel):
    quantity: Optional[int] = None
    price_at_purchase: Optional[Decimal] = None


class OrderItemResponse(BaseModel):
    id: int
    order_id: int
    product_id: int
    quantity: int
    price_at_purchase: Decimal

    model_config = {"from_attributes": True}
