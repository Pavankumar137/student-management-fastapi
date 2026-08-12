from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

import crud 
#from schemas import Student as StudentSchema
from schemas import StudentCreate,StudentUpdate,StudentResponse
from database import SessionLocal

router = APIRouter()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()    

# @router.post("/students")
@router.post("/students", response_model=StudentResponse)
def create_student(student:StudentCreate,db:Session=Depends(get_db)):
    # return crud.create_student(db,student)
    try:
        return crud.create_student(db,student)
    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="student ID already exists"
        )


   
# @router.get("/students")
@router.get("/students", response_model=list[StudentResponse])
def get_students(db:Session=Depends(get_db)):
    return crud.get_students(db)

# @router.get("/students/{id}")
@router.get("/students/{id}", response_model=StudentResponse)
def get_student(id:int,db:Session=Depends(get_db)):
    # return crud.get_students(db,id)

    #HTTP Error Handling
    student = crud.get_student(db,id)
    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return student

# @router.put("/students/{id}")
@router.put("/students/{id}", response_model=StudentResponse)
def update_students(id:int,student:StudentUpdate,db:Session=Depends(get_db)):
    # return crud.update_students(db,id,student)
    update_student= crud.update_students(db,id,student)

    if not update_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return update_student
    
@router.delete("/students/{id}")
def delete_student(id:int,db:Session=Depends(get_db)):
    # return crud.delete_student(db,id)
    
    #HTTP Error Handling
    student = crud.delete_student(db,id)
    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return {
        "message":"Student deleted successfully"
    }
