# schemas/student.py

from pydantic import BaseModel, EmailStr

class StudentCreate(BaseModel):

    first_name:str

    last_name:str

    email:EmailStr

    phone:str

    password:str


class UpdateStudent(BaseModel):

    first_name: str
    last_name: str
    email: EmailStr
    phone: str    