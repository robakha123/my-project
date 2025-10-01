from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
name: str
email: EmailStr
role: Optional[str] = 'student'


class UserCreate(UserBase):
pass


class UserOut(UserBase):
id: int
class Config:
orm_mode = True


class CourseBase(BaseModel):
title: str
description: Optional[str]


class CourseCreate(CourseBase):
pass


class CourseOut(CourseBase):
id: int
class Config:
orm_mode = True


class EnrollmentCreate(BaseModel):
user_id: int
course_id: int
status: Optional[str] = 'active'


class AssignmentCreate(BaseModel):
course_id: int
title: str
due_date: Optional[datetime]


class AssignmentOut(BaseModel):
id: int
course_id: int
title: str
due_date: Optional[datetime]
class Config:
orm_mode = True


class SubmissionCreate(BaseModel):
assignment_id: int
user_id: int
file_url: str


class SubmissionOut(BaseModel):
id: int
assignment_id: int
user_id: int
file_url: str
grade: Optional[float]
class Config:
orm_mode = True