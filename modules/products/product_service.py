from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database.database import get_db
from database.models import Product

from modules.products.product_dto import CreateProductRequest

from modules.products.product_connector import (
    create_product,
    get_product_by_id,
    get_all_products,
    update_product,
    delete_product
)

from utils.jwt_handler import verify_token

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.post("/create")
def add_product(
    request: CreateProductRequest,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):

    product = Product(
        product_name=request.product_name,
        price=request.price,
        stock=request.stock,
        created_by=user["user_id"]
    )

    return create_product(
        db,
        product
    )

@router.get("/")
def fetch_all_products(
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db)
):

    return get_all_products(
        db,
        limit,
        offset
    )

@router.get("/{product_id}")
def fetch_product_by_id(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    return product

@router.put("/{product_id}")
def edit_product(
    product_id: int,
    request: CreateProductRequest,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):

    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    product.product_name = request.product_name
    product.price = request.price
    product.stock = request.stock

    return update_product(
        db,
        product
    )

@router.delete("/{product_id}")
def remove_product(
    product_id: int,
    db: Session = Depends(get_db),
    user=Depends(verify_token)
):

    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product Not Found"
        )

    delete_product(
        db,
        product
    )

    return {
        "message": "Product Deleted Successfully"
    }