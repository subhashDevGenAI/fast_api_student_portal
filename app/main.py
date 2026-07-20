from fastapi import FastAPI


from app.routers.student  import router as student_router
from app.routers.course import router as course_router
from app.routers.login import router as login_router
from app.routers.auth import router as auth_router

app = FastAPI()

# studnent register
app.include_router(
    student_router,
    prefix="/students",
    tags=["Students"]
)

# course register
app.include_router(
    course_router,
    prefix="/courses",
    tags=["Courses"]
)

# get all course
app.include_router(
    course_router,
    prefix="/courses", 
    tags=["Courses"]
    )

# login student api
app.include_router(
    login_router,
    prefix="/login",
    tags=["Login"]
    )

# get all register student
app.include_router(
    student_router,
    prefix="/student",
    tags=["student"]

)

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["registration"])

app.include_router(
    student_router,
    prefix="/student",
    tags=["profile"]

)

app.include_router(
    student_router,
    prefix="/student",
    tags=["update_profile"]

)


@app.get("/")
def home():

    return {

        "message":"MongoDB Student Portal"

    }