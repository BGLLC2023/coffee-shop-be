from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.schemas.order_item import OrderItemCreate, OrderItemResponse


class OrderCreate(BaseModel):
    status: Optional[str] = "pending"
    order_items: list[OrderItemCreate]


class OrderUpdate(BaseModel):
    status: Optional[str] = None


class OrderResponse(BaseModel):
    id: int
    customer_id: int
    status: str
    created_at: datetime
    order_items: list[OrderItemResponse] = []

    model_config = {"from_attributes": True}
