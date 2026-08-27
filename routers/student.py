from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import crud
from auth import get_current_admin, get_current_user
from database import SessionLocal
from schemas import (
    PartialStudentUpdate,
    StudentCreate,
    StudentResponse,
    StudentUpdate,
)


router = APIRouter()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/students", response_model=StudentResponse)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    db_user = crud.get_user_by_username(db, current_user)

    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    try:
        return crud.create_student(db, student, db_user.id)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Student ID already exists",
        )


@router.get("/students", response_model=list[StudentResponse])
def get_students(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    course: str | None = None,
    location: str | None = None,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    return crud.get_students(
        db,
        skip,
        limit,
        course,
        location,
        current_user,
    )


@router.get("/students/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    student = crud.get_student_by_id(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    return student


@router.put("/students/{id}", response_model=StudentResponse)
def update_student(
    id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    updated_student = crud.update_student(db, id, student)

    if not updated_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    return updated_student


@router.delete("/students/{id}")
def delete_student(
    id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),
):
    student = crud.delete_student(db, id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    return {
        "message": "Student deleted successfully"
    }


@router.patch("/students/{id}", response_model=StudentResponse)
def patch_student(
    id: int,
    student: PartialStudentUpdate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_admin),
):
    partial_updated_student = crud.update_student_partial(
        db,
        id,
        student,
    )

    if not partial_updated_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    return partial_updated_student