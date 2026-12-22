from fastapi import APIRouter, HTTPException, Depends
from schemas.student_schema import StudentCreate, StudentUpdate
from services.student_api_service import StudentAPIService
from sqlalchemy.orm import Session
from config.database import get_db
from core.dependencies import get_current_user

router = APIRouter(
    prefix="/students",
    tags=["Students"],
    dependencies=[Depends(get_current_user)]
)

student_service = StudentAPIService()


@router.get("")
def get_students(db: Session = Depends(get_db)):
    return student_service.get_students(db)


@router.post("", status_code=201)
def add_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    result = student_service.add_student(
        db, student.model_dump()
    )

    if result is None:
        raise HTTPException(
            status_code=409,
            detail="Student ID already exists"
        )

    return result

@router.put("/{student_id}")
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):
    result = student_service.update_student(
        db, student_id, student.model_dump()
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return result

@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    result = student_service.delete_student(db, student_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {"message": "Student deleted successfully"}