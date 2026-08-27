from sqlalchemy.orm import Session

from auth import hash_password
from models import Student, User
from schemas import (
    PartialStudentUpdate,
    StudentCreate,
    StudentUpdate,
    UserCreate,
)


def create_student(
    db: Session,
    student: StudentCreate,
    user_id: int,
):
    new_student = Student(
        course=student.course,
        location=student.location,
        user_id=user_id,
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


def get_students(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    course: str | None = None,
    location: str | None = None,
    username: str | None = None,
):
    query = db.query(Student)

    if username:
        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if not user:
            return []

        query = query.filter(Student.user_id == user.id)

    if course:
        query = query.filter(Student.course == course)

    if location:
        query = query.filter(Student.location == location)

    return query.offset(skip).limit(limit).all()


def get_student_by_id(
    db: Session,
    student_id: int,
):
    return (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )


def update_student(
    db: Session,
    student_id: int,
    student: StudentUpdate,
):
    existing_student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if not existing_student:
        return None

    existing_student.course = student.course
    existing_student.location = student.location

    db.commit()
    db.refresh(existing_student)

    return existing_student


def update_student_partial(
    db: Session,
    student_id: int,
    student_data: PartialStudentUpdate,
):
    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if not student:
        return None

    if student_data.course is not None:
        student.course = student_data.course

    if student_data.location is not None:
        student.location = student_data.location

    db.commit()
    db.refresh(student)

    return student


def delete_student(
    db: Session,
    student_id: int,
):
    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if not student:
        return None

    db.delete(student)
    db.commit()

    return student


def create_user(
    db: Session,
    user: UserCreate,
):
    hashed_password = hash_password(user.password)

    new_user = User(
        username=user.username,
        password_hash=hashed_password,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def get_user_by_username(
    db: Session,
    username: str,
):
    return (
        db.query(User)
        .filter(User.username == username)
        .first()
    )