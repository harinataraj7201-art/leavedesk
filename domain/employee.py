from pydantic import BaseModel, EmailStr


class Employee(BaseModel):
    employee_id: int
    name: str
    email: EmailStr