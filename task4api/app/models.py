# app/models.py
from sqlalchemy import Column, Integer, String, ForeignKey, Enum, Date, Float
from sqlalchemy.orm import relationship
from .database import Base
import enum

class User(Base): # <--- هذا هو السطر 4
    __tablename__ = "users" # <--- يجب أن يكون له 4 مسافات بادئة
    id = Column(Integer, primary_key=True, index=True) # <--- يجب أن يكون له 4 مسافات بادئة
    name = Column(String, index=True) # <--- يجب أن يكون له 4 مسافات بادئة
    email = Column(String, unique=True, index=True) # <--- يجب أن يكون له 4 مسافات بادئة
    role = Column(String)

    enrollments = relationship("Enrollment", back_populates="user")
    submissions = relationship("Submission", back_populates="submitter")

# يجب تكرار هذا التصحيح لجميع الأصناف الأخرى (Course, Enrollment, Assignment, Submission)