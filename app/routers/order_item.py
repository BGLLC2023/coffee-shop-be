from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database.database import get_db
from app.models.models import OrderItem
from app.schemas.order_item import OrderItemCreate, OrderItemUpdate, OrderItemResponse

router = APIRouter(prefix="/order-items", tags=["order-items"])


@router.post("/", response_model=OrderItemResponse, status_code=201)
async def create_order_item(payload: OrderItemCreate, db: AsyncSession = Depends(get_db)):
    order_item = OrderItem(**payload.model_dump())
    db.add(order_item)
    await db.commit()
    await db.refresh(order_item)
    return order_item


@router.get("/", response_model=list[OrderItemResponse])
async def get_order_items(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(OrderItem))
    return result.scalars().all()


@router.get("/{item_id}", response_model=OrderItemResponse)
async def get_order_item(item_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(OrderItem).where(OrderItem.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Order item not found")
    return item


@router.patch("/{item_id}", response_model=OrderItemResponse)
async def update_order_item(item_id: int, payload: OrderItemUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(OrderItem).where(OrderItem.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Order item not found")
    for field, value in payload.model_dump(exclude_none=True).items():
        setattr(item, field, value)
    await db.commit()
    await db.refresh(item)
    return item


@router.delete("/{item_id}", status_code=204)
async def delete_order_item(item_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(OrderItem).where(OrderItem.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Order item not found")
    await db.delete(item)
    await db.commit()
