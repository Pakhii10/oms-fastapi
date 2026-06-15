from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database.database import get_db
from database.models import Product

from utils.jwt_handler import verify_token

from modules.payments.payment_connector import (
    get_payment_by_order_id,
    update_payment,
    get_order_by_id,
    update_order,
    get_order_items
)

from modules.products.product_connector import (
    get_product_by_id,
    update_product
)

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)

@router.post("/pay/{order_id}")
def pay_order(order_id: int,db: Session = Depends(get_db),user=Depends(verify_token)):

    payment = get_payment_by_order_id(db,order_id)

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Payment Not Found"
        )

    order = get_order_by_id(db,order_id)

    payment.payment_status = "SUCCESS"

    order.status = "COMPLETED"

    update_payment(db,payment)

    update_order(db,order)

    return {
        "message": "Payment Successful",
        "order_id": order_id
    }
   


@router.post("/cancel/{order_id}")
def cancel_payment(order_id: int,db: Session = Depends(get_db),user=Depends(verify_token)):

    payment = get_payment_by_order_id(db,order_id)

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Payment Not Found"
        )

    order = get_order_by_id(db,order_id)

    order_items = get_order_items(db,order_id)

    # Restore stock
    for item in order_items:

        product = get_product_by_id(db,item.product_id)

        product.stock += item.quantity

        update_product(db,product)

    payment.payment_status = "CANCELLED"

    order.status = "CANCELLED"

    update_payment(db,payment)

    update_order(db,order)

    return {
        "message": "Payment Cancelled",
        "stock_restored": True,
        "order_id": order_id
    }