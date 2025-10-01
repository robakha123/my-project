from sqlalchemy.orm import Session
db.refresh(db_course)
return db_course


def update_course(db: Session, course_id: int, data: schemas.CourseCreate):
course = db.query(models.Course).filter(models.Course.id == course_id).first()
if not course:
return None
course.title = data.title
course.description = data.description
db.commit()
db.refresh(course)
return course


# Enrollments


def create_enrollment(db: Session, enrollment: schemas.EnrollmentCreate):
db_en = models.Enrollment(user_id=enrollment.user_id, course_id=enrollment.course_id, status=enrollment.status)
db.add(db_en)
db.commit()
db.refresh(db_en)
return db_en


# Assignments


def create_assignment(db: Session, assignment: schemas.AssignmentCreate):
db_a = models.Assignment(course_id=assignment.course_id, title=assignment.title, due_date=assignment.due_date)
db.add(db_a)
db.commit()
db.refresh(db_a)
return db_a


def list_assignments_for_course(db: Session, course_id: int):
return db.query(models.Assignment).filter(models.Assignment.course_id == course_id).all()


# Submissions


def create_submission(db: Session, submission: schemas.SubmissionCreate):
db_s = models.Submission(assignment_id=submission.assignment_id, user_id=submission.user_id, file_url=submission.file_url)
db.add(db_s)
db.commit()
db.refresh(db_s)
return db_s


def grade_submission(db: Session, submission_id: int, grade: float):
s = db.query(models.Submission).filter(models.Submission.id == submission_id).first()
if not s:
return None
s.grade = grade
db.commit()
db.refresh(s)
return s