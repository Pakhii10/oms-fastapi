from database.models import (Payment,Order,OrderItem)

def get_payment_by_order_id(db,order_id):

    return db.query(Payment).filter(Payment.order_id == order_id).first()


def update_payment(db,payment):

    db.commit()
    db.refresh(payment)
    return payment


def get_order_by_id(db,order_id):

    return db.query(Order).filter(Order.order_id == order_id).first()


def update_order(db,order):

    db.commit()
    db.refresh(order)

    return order


def get_order_items(db,order_id):

    return db.query(OrderItem).filter(OrderItem.order_id == order_id).all()