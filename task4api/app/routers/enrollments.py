from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import get_db


router = APIRouter(prefix="/enrollments", tags=["enrollments"])


@router.post("/", response_model=dict)
def enroll_student(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
# (Optional) add checks: user exists, course exists
en = crud.create_enrollment(db, enrollment)
return {"id": en.id, "status": en.status}