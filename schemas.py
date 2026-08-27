from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    course: str = Field(
        min_length=2,
        max_length=100,
    )
    location: str = Field(
        min_length=2,
        max_length=100,
    )


class StudentUpdate(BaseModel):
    course: str = Field(
        min_length=2,
        max_length=100,
    )
    location: str = Field(
        min_length=2,
        max_length=100,
    )


class PartialStudentUpdate(BaseModel):
    course: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )
    location: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )


class StudentResponse(BaseModel):
    id: int
    course: str
    location: str

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str

    model_config = ConfigDict(from_attributes=True)


class UserLogin(BaseModel):
    username: str
    password: str