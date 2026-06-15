from database.models import (
    Order,
    OrderItem,
    Payment
)

def create_order(db, order):

    db.add(order)
    db.commit()
    db.refresh(order)

    return order

def create_order_item(db, order_item):

    db.add(order_item)
    db.commit()
    db.refresh(order_item)

    return order_item

def get_order_by_id(db,order_id):

    return db.query(Order).filter(Order.order_id == order_id).first()

def get_orders_by_user_id(db,user_id):

    return db.query(Order).filter(Order.user_id == user_id).all()

def create_payment(db,payment):

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment

def get_payment_by_order_id(db,order_id):

    return db.query(Payment).filter(Payment.order_id == order_id).first()

def update_order(db,order):

    db.commit()
    db.refresh(order)

    return order

def update_payment(db,payment):

    db.commit()
    db.refresh(payment)

    return payment