from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import get_db


router = APIRouter(prefix="/courses", tags=["courses"])


@router.get("/", response_model=list[schemas.CourseOut])
def list_courses(db: Session = Depends(get_db)):
return crud.get_courses(db)


@router.post("/", response_model=schemas.CourseOut)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
return crud.create_course(db, course)


@router.put("/{course_id}", response_model=schemas.CourseOut)
def update_course(course_id: int, data: schemas.CourseCreate, db: Session = Depends(get_db)):
c = crud.update_course(db, course_id, data)
if not c:
raise HTTPException(status_code=404, detail='Course not found')
return c