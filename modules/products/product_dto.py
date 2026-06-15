from pydantic import BaseModel


class CreateProductRequest(BaseModel):
    product_name: str
    price: float
    stock: int