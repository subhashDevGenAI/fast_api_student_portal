from pydantic import BaseModel,EmailStr,Field
from typing import Literal
from datetime import date

class Registration(BaseModel):

    name: str = Field(..., min_length=3, max_length=100)

    dob: date

    mobile: str = Field(..., min_length=10, max_length=10)

    email: EmailStr

    gender: Literal["Male", "Female", "Other"]

    role: Literal["student", "teacher", "admin", "super_admin"]

    password: str

    is_active: bool = True




