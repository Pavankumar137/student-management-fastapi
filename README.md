# Student Management System

A RESTful Student Management API built using FastAPI, PostgreSQL, SQLAlchemy, and Pydantic.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn
- psycopg2
- python-dotenv

## Features

- Create a student
- Get all students
- Get student by ID
- Update student
- Delete student
- Request validation using Pydantic
- PostgreSQL database integration
- SQLAlchemy ORM
- HTTP error handling
- Environment variable configuration
- Duplicate student ID handling

## Project Structure

```text
Student_Management_System/
│
├── routers/
│   └── student.py
│
├── .env
├── .gitignore
├── crud.py
├── database.py
├── main.py
├── models.py
├── requirements.txt
├── schemas.py
└── README.md