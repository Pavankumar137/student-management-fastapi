from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import crud
from auth import (
    create_access_token,
    create_refresh_token,
    get_current_admin,
    get_current_user,
    verify_password,
    verify_refresh_token,
)
from database import SessionLocal
from schemas import UserCreate, UserLogin, UserResponse


router = APIRouter()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/register", response_model=UserResponse)
def register(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    existing_user = crud.get_user_by_username(
        db,
        user.username,
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists",
        )

    try:
        return crud.create_user(db, user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Username already exists",
        )


@router.post("/login")
def login(
    user: UserLogin,
    db: Session = Depends(get_db),
):
    db_user = crud.get_user_by_username(
        db,
        user.username,
    )

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
        )

    if not verify_password(
        user.password,
        db_user.password_hash,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
        )

    access_token = create_access_token(
        db_user.username,
        db_user.role,
    )

    refresh_token = create_refresh_token(
        db_user.username,
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


@router.post("/refresh")
def refresh_token(refresh_token: str):
    username = verify_refresh_token(refresh_token)

    db = SessionLocal()

    try:
        db_user = crud.get_user_by_username(
            db,
            username,
        )

        if not db_user:
            raise HTTPException(
                status_code=401,
                detail="User not found",
            )

        new_access_token = create_access_token(
            db_user.username,
            db_user.role,
        )

        return {
            "access_token": new_access_token,
            "token_type": "bearer",
        }

    finally:
        db.close()


@router.get("/me")
def get_me(
    current_user: str = Depends(get_current_user),
):
    return {
        "username": current_user,
    }


@router.get("/admin-test")
def admin_test(
    current_user: str = Depends(get_current_admin),
):
    return {
        "message": "Welcome Admin",
        "username": current_user,
    }