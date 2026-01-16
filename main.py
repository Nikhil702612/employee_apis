from fastapi import FastAPI, Depends
from pydantic import BaseModel, EmailStr
from typing import Optional
from app.db_generate import create_tables
from app.utils import verify_token
from app.helper_main import (create_employee, list_employees,get_employee,update_employee,delete_employee,)
from app.auth.auth_router import router as auth_router

app = FastAPI(title="Habot Employee Management API")

app.include_router(auth_router)


@app.on_event("startup")
def startup():
    create_tables()


class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    department: Optional[str] = None
    role: Optional[str] = None


class EmployeeUpdate(BaseModel):
    name: str
    department: Optional[str] = None
    role: Optional[str] = None


@app.post("/api/employees/", status_code=201,tags=["Employees"], dependencies=[Depends(verify_token)])
def add_employee(emp: EmployeeCreate):
    return create_employee(emp.dict())


@app.get("/api/employees/", tags=["Employees"] ,dependencies=[Depends(verify_token)])
def get_employees(
    page: int = 1,
    department: Optional[str] = None,
    role: Optional[str] = None,
):
    return list_employees(page, department, role)


@app.get("/api/employees/{emp_id}/", tags=["Employees"],dependencies=[Depends(verify_token)])
def fetch_employee(emp_id: int):
    return get_employee(emp_id)


@app.put("/api/employees/{emp_id}/", tags=["Employees"],dependencies=[Depends(verify_token)])
def modify_employee(emp_id: int, emp: EmployeeUpdate):
    return update_employee(emp_id, emp.dict())


@app.delete("/api/employees/{emp_id}/",tags=["Employees"], status_code=204, dependencies=[Depends(verify_token)])
def remove_employee(emp_id: int):
    delete_employee(emp_id)
