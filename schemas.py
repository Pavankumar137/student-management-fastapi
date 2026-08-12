from pydantic import BaseModel

# class Student(BaseModel):
#     id:  int
#     course : str
#     location : str

#HTTP Exception
class StudentCreate(BaseModel):
    id: int
    course: str
    location: str


class StudentUpdate(BaseModel):
    course: str
    location: str


class StudentResponse(BaseModel):
    id: int
    course: str
    location: str

    class Config:
        from_attributes = True  