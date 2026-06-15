from sqlalchemy import Column, Integer, String, TIMESTAMP,ForeignKey,DECIMAL,Text
from sqlalchemy.sql import func

from database.database import Base


class User(Base):

    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )

class Product(Base):

    __tablename__ = "products"

    product_id = Column(Integer,primary_key=True,index=True)
    product_name = Column(String(100),nullable=False)
    price = Column(DECIMAL(10,2),nullable=False)

    stock = Column(Integer,nullable=False)

    created_by = Column(Integer,ForeignKey("users.id"))


class Order(Base):

    __tablename__ = "orders"

    order_id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("users.id"))
    total_amount = Column(DECIMAL(10,2))
    status = Column(String(20),default="PENDING")

class OrderItem(Base):

    __tablename__ = "order_items"

    item_id = Column(Integer,primary_key=True,index=True)
    order_id = Column(Integer,ForeignKey("orders.order_id"))
    product_id = Column(Integer,ForeignKey("products.product_id"))
    quantity = Column(Integer)
    price = Column(DECIMAL(10,2))

class Payment(Base):

    __tablename__ = "payments"

    payment_id = Column(Integer,primary_key=True,index=True)
    order_id = Column(Integer,ForeignKey("orders.order_id"))
    amount = Column(DECIMAL(10,2))
    qr_code = Column(Text)
    payment_status = Column(String(20))