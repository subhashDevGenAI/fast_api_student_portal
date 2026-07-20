# routers/student.py

from fastapi import APIRouter

from app.schemas.student import StudentCreate,UpdateStudent

from app.crud.student import create_student,get_all_students,get_student_profile,update_student

router = APIRouter()


@router.post("/register")

def register(student:StudentCreate):

    return create_student(student)

@router.get("/students")
def get_students():
    return get_all_students()

@router.get("/profile/{student_id}")
def profile(student_id: str):
    return get_student_profile(student_id)


@router.put("/profile/{student_id}")
def update_profile(student_id: str, student: UpdateStudent):
    return update_student(student_id, student)