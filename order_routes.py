from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies import get_session
from schemas import OrderSchema
from models import Order

order_router = APIRouter(prefix="/orders", tags=["orders"])

@order_router.get("/") # http://127.0.0.1:8000/orders/
async def orders():
    return { "message": "You have accessed the order routes" }, 200

@order_router.post("/register_order")
async def register_order(o: OrderSchema, session = Depends):
    new_order = Order(o.user_id)
    session.add(new_order)
    session.commit()
    return { "message": "Order created with success"}, 200