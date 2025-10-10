from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


# --- Base Schemas (لإدخال وتحديث البيانات) ---

class UserCreate(BaseModel):
    name: str
    email: str
    role: str = "student"


class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None


class CourseUpdate(CourseCreate):
    pass


class EnrollmentCreate(BaseModel):
    user_id: int
    course_id: int


class AssignmentCreate(BaseModel):
    title: str
    due_date: datetime


class SubmissionCreate(BaseModel):
    assignment_id: int
    user_id: int
    file_url: str


class SubmissionGrade(BaseModel):
    grade: float


# --- Response Schemas (لتحديد شكل البيانات المرجعة) ---
# نستخدم model_config لـ Pydantic v2 لحل مشكلة TypeError

class User(UserCreate):
    id: int
    model_config = {'from_attributes': True}


class Course(CourseCreate):
    id: int
    model_config = {'from_attributes': True}


class Enrollment(EnrollmentCreate):
    id: int
    status: str
    model_config = {'from_attributes': True}


class Assignment(AssignmentCreate):
    id: int
    course_id: int
    model_config = {'from_attributes': True}


class Submission(SubmissionCreate):
    id: int
    submitted_at: datetime
    grade: Optional[float] = None
    model_config = {'from_attributes': True}