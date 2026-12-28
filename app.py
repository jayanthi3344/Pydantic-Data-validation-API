from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr, ConfigDict
from pydantic import field_validator
from typing import Literal
from re import fullmatch
app = FastAPI(
 title="Student Registration API",
 description="API with rigorous Pydantic validation",
 version="1.0"
)
# Pydantic validation schema
class StudentInput(BaseModel):
 model_config = ConfigDict(
 str_strip_whitespace=True,
 extra="forbid"
 )
 name: str = Field(
 min_length=2,
 max_length=50,
 description="Student full name"
 )
 age: int = Field(ge=16, le=100)
 email: EmailStr
 phone: str = Field(
 pattern=r"^[6-9][0-9]{9}$",
 description="10-digit Indian mobile number"
 )
 course: Literal["BSc", "BCom", "BA", "BCA"]
 marks: float = Field(ge=0, le=100)
 @classmethod
 def validate_name(cls, value):
 if not fullmatch(r"[A-Za-z ]+", value):
 raise ValueError(
 "Name must contain only letters and spaces"
 )
 return value
 # Field-level validation is implemented below.
 # Pydantic will also validate Field constraints.
# Store registered students in memory for this demonstration.
students = []
@app.get("/")
def home():
 return {"message": "Student Registration API is running"} Pydantic Data Validation using FastAPI Page 3
@app.post("/students", status_code=status.HTTP_201_CREATED)
def register_student(student: StudentInput):
 # Check for an already registered email.
 for existing in students:
 if existing["email"] == str(student.email):
 raise HTTPException(
 status_code=status.HTTP_409_CONFLICT,
 detail="A student with this email is already registered"
 )
 student_data = student.model_dump()
 student_data["email"] = str(student.email)
 students.append(student_data)
 return {
 "message": "Student registered successfully",
 "student": student_data
 }
@app.get("/students")
def get_students():
 return {
 "total_students": len(students),
 "students": students
 }
Important correction for the name rule: Pydantic v2 uses @field_validator for field-level custom validation. Add
the import and validator shown below so the name rule is actually executed.
# Add field_validator to the pydantic import:
from pydantic import field_validator
# Inside the StudentInput class, replace the validate_name
# method with this validator:
 @field_validator("name")
 @classmethod
 def check_name(cls, value):
 if not fullmatch(r"[A-Za-z ]+", value):
 raise ValueError(
 "Name must contain only letters and spaces"
 )
 return value

