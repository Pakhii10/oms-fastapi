from pydantic import BaseModel
from typing import List


class OrderItemRequest(BaseModel):
    product_id: int
    quantity: int


class CreateOrderRequest(BaseModel):
    items: List[OrderItemRequest]

class OrderResponse(BaseModel):
    order_id: int
    total_amount: float
    status: str