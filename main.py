# from fastapi import FastAPI

# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],     # allows GET, POST, PUT, DELETE etc
#     allow_headers=["*"],
# )



from fastapi import FastAPI

from database.database import engine
from database.models import Base
from modules.auth.auth_service import router as auth_router
from modules.products.product_service import router as product_router
from modules.orders.order_service import router as order_router
from modules.payments.payment_service import router as payment_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


app = FastAPI()

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(product_router)
app.include_router(order_router)



app.include_router(payment_router)

@app.get("/")
def home():
    return {"message": "oms API Running"}