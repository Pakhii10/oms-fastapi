from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from database.database import get_db
from database.models import User
from utils.jwt_handler import verify_token
from modules.auth.auth_dto import (
    RegisterRequest,
    LoginRequest
)

from modules.auth.auth_connector import (
    get_user_by_username,
    get_user_by_email,
    create_user
)

from utils.jwt_handler import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.get("/me")
def get_me(
    user=Depends(verify_token)
):
    return user

@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):

    existing_user = get_user_by_username(
        db,
        request.username
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    existing_email = get_user_by_email(
        db,
        request.email
    )

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    user = User(
        username=request.username,
        email=request.email,
        password=hash_password(
            request.password
        )
    )

    create_user(db, user)

    return {
        "message": "User registered successfully"
    }

@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    user = get_user_by_username(
        db,
        request.username
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
        request.password,
        user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {
            "user_id": user.id,
            "username": user.username
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }