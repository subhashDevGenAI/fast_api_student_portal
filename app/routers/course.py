from fastapi import APIRouter
from app.schemas.course import CourseCreate
from app.crud.course import create_course,get_all_courses


router=APIRouter()

@router.post("/create")
def add_course(course:CourseCreate):
    return create_course(course)

@router.get("/courses")
def get_courses():
    return get_all_courses()