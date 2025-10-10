from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

#from app import crud, models, schemas
# app/main.py
# ...
from app import crud, models, schemas
from .database import get_db, engine
# ...
#from .database import get_db, engine

app = FastAPI(title="LMS FastAPI API")


# -----------------------------------------------
# Users Endpoints: GET, POST, DELETE
# -----------------------------------------------

@app.post("/users/", response_model=schemas.User)
def create_a_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.create_user(db=db, user=user)
    return db_user


@app.get("/users/", response_model=List[schemas.User])
def read_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users


@app.delete("/users/{user_id}", response_model=schemas.User)
def delete_a_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.delete_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


# -----------------------------------------------
# Courses Endpoints: GET, POST, PUT
# -----------------------------------------------

@app.post("/courses/", response_model=schemas.Course)
def create_a_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db=db, course=course)


@app.get("/courses/", response_model=List[schemas.Course])
def read_all_courses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    courses = crud.get_courses(db, skip=skip, limit=limit)
    return courses


@app.put("/courses/{course_id}", response_model=schemas.Course)
def update_a_course(course_id: int, course: schemas.CourseUpdate, db: Session = Depends(get_db)):
    db_course = crud.update_course(db, course_id, course)
    if db_course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course


# -----------------------------------------------
# Enrollments Endpoint: POST
# -----------------------------------------------

@app.post("/enrollments/", response_model=schemas.Enrollment)
def enroll_a_student(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    user = crud.get_user(db, enrollment.user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    db_enrollment = crud.enroll_user(db, enrollment)
    return db_enrollment


# -----------------------------------------------
# Assignments Endpoints: Create and List for a course
# -----------------------------------------------

@app.post("/courses/{course_id}/assignments/", response_model=schemas.Assignment)
def create_a_course_assignment(course_id: int, assignment: schemas.AssignmentCreate, db: Session = Depends(get_db)):
    if db.query(models.Course).filter(models.Course.id == course_id).first() is None:
        raise HTTPException(status_code=404, detail="Course not found")

    return crud.create_assignment(db=db, course_id=course_id, assignment=assignment)


@app.get("/courses/{course_id}/assignments/", response_model=List[schemas.Assignment])
def get_course_assignments(course_id: int, db: Session = Depends(get_db)):
    assignments = crud.get_course_assignments(db, course_id)
    return assignments


# -----------------------------------------------
# Submissions Endpoints: Submit and Grade
# -----------------------------------------------

@app.post("/submissions/", response_model=schemas.Submission)
def submit_assignment(submission: schemas.SubmissionCreate, db: Session = Depends(get_db)):
    if crud.get_user(db, submission.user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    if db.query(models.Assignment).filter(models.Assignment.id == submission.assignment_id).first() is None:
        raise HTTPException(status_code=404, detail="Assignment not found")

    return crud.create_submission(db=db, submission=submission)


@app.put("/submissions/{submission_id}/grade", response_model=schemas.Submission)
def grade_a_submission(submission_id: int, grade: schemas.SubmissionGrade, db: Session = Depends(get_db)):
    db_submission = crud.grade_submission(db, submission_id, grade)
    if db_submission is None:
        raise HTTPException(status_code=404, detail="Submission not found")
    return db_submission