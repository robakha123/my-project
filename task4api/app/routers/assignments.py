from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import get_db


router = APIRouter(prefix="/assignments", tags=["assignments"])


@router.post("/", response_model=schemas.AssignmentOut)
def create_assignment(a: schemas.AssignmentCreate, db: Session = Depends(get_db)):
return crud.cr