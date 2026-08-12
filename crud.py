from sqlalchemy.orm import Session
from models import Student
# from schemas import Student as StudentSchema
from schemas import StudentCreate,StudentUpdate,StudentResponse

# post
def create_student(db:Session,student:StudentCreate):
    new_student= Student(
        id = student.id,
        course = student.course,
        location = student.location
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student
#get
def get_students(db:Session):
    students = db.query(Student).all()
    return students

#get students by "ID"
def get_student(db:Session,student_id:int):
    student = db.query(Student).filter(Student.id == student_id).first()
    return student

#put
def update_students(db:Session,student_id:int,student:StudentUpdate):

    existing_student=(
        db.query(Student).filter(Student.id==student_id).first()
    )
    if existing_student:
        existing_student.course= student.course
        existing_student.location = student.location

        db.commit()
        db.refresh(existing_student)

    return existing_student

#delete
def delete_student(db:Session,student_id:int):
    student = (
        db.query(Student).filter(Student.id==student_id).first()
    )
    if student:
        db.delete(student)
        db.commit()
    return student    