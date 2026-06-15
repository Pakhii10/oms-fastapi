from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database.database import get_db
from database.models import (Order,OrderItem,Payment)

from modules.orders.order_dto import (CreateOrderRequest)

from modules.orders.order_connector import (create_order,create_order_item,create_payment)

from modules.products.product_connector import (get_product_by_id,update_product)

from utils.jwt_handler import verify_token
from utils.qr_generator import generate_qr
BASE_URL = "http://127.0.0.1:8000"
router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)
@router.post("/create")
def create_new_order(request: CreateOrderRequest,db: Session = Depends(get_db),user=Depends(verify_token)):

    total_amount = 0

    product_details = []

    # Validate products and calculate bill
    for item in request.items:

        product = get_product_by_id(db,item.product_id)

        if not product:
            raise HTTPException(status_code=404,detail=f"Product {item.product_id} not found")

        if product.stock < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for {product.product_name}"
            )

        total_amount += (
            float(product.price)
            * item.quantity
        )

        product_details.append(
            {
                "product": product,
                "quantity": item.quantity
            }
        )

    # Reduce stock
    for item in product_details:

        product = item["product"]
        product.stock -= item["quantity"]

        update_product(db,product)

    # Create Order
    order = Order(
        user_id=user["user_id"],
        total_amount=total_amount,
        status="Pending"
    )

    order = create_order(
        db,
        order
    )
    qr_path=generate_qr(order.order_id,total_amount)

    # Create Order Items
    for item in product_details:

        product = item["product"]

        order_item = OrderItem(
            order_id=order.order_id,
            product_id=product.product_id,
            quantity=item["quantity"],
            price=product.price
        )

        create_order_item(
            db,
            order_item
        )

    # Create Payment
    payment = Payment(
        order_id=order.order_id,
        amount=total_amount,
        qr_code=qr_path,
        payment_status="PENDING"
    )

    create_payment(
        db,
        payment
    )

    return {
        "order_id": order.order_id,
        "total_amount": total_amount,
        "payment_status": "PENDING",
        "qr_url" : f"{BASE_URL}/uploads/{os.path.basename(qr_path)}",
        "message": "Order Created Successfully"
    }