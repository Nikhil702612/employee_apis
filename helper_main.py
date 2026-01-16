from fastapi import HTTPException
from app.db_handler import DBHandler
from app.constants import *


def create_employee(data):
    db = DBHandler()
    if not data["name"]:
        raise HTTPException(status_code=HTTP_STATUS_CODE_400,detail="Name cannot be empty")

    exists = db.fetchone("SELECT id FROM employees WHERE email=?",(data["email"],),
    )
    if exists:
        raise HTTPException(status_code=HTTP_STATUS_CODE_400,detail="Email already exists")

    db.execute(
        """
        INSERT INTO employees (name, email, department, role,date_joined)
        VALUES (?, ?, ?, ?,DATE('now'))
        """,
        (
            data["name"],
            data["email"],
            data.get("department"),
            data.get("role"),

        ),
    )

    return {s_status:s_success,s_status_code:HTTP_STATUS_CODE_201,"message": "Employee created"}


def list_employees(page, department, role):
    db = DBHandler()
    offset = (page - 1) * PAGE_LIMIT
    query = "SELECT * FROM employees WHERE 1=1"
    params = []

    if department:
        query += " AND department=?"
        params.append(department)
    if role:
        query += " AND role=?"
        params.append(role)

    query += " LIMIT ? OFFSET ?"
    params.extend([PAGE_LIMIT, offset])

    rows = db.fetchall(query, tuple(params))

    if not rows:
        raise HTTPException(status_code=HTTP_STATUS_CODE_404, detail="No employees found",)

    return [dict(r) for r in rows]


def get_employee(emp_id):
    db = DBHandler()
    emp = db.fetchone(
        "SELECT * FROM employees WHERE id=?",
        (emp_id,),
    )

    if not emp:
        raise HTTPException(status_code=HTTP_STATUS_CODE_404,detail="Employee not found",)

    return dict(emp)


def update_employee(emp_id, data):
    db = DBHandler()

    if not db.fetchone("SELECT id FROM employees WHERE id=?", (emp_id,)):
        raise HTTPException(status_code=HTTP_STATUS_CODE_404,detail="Employee not found",)

    db.execute(
        """
        UPDATE employees
        SET name=?, department=?, role=?
        WHERE id=?
        """,
        (
            data["name"],
            data.get("department"),
            data.get("role"),
            emp_id,
        ),
    )

    return {s_status:s_success,s_status_code:HTTP_STATUS_CODE_200,"message": "Employee updated"}


def delete_employee(emp_id):
    db = DBHandler()

    if not db.fetchone("SELECT id FROM employees WHERE id=?", (emp_id,)):
        raise HTTPException(status_code=HTTP_STATUS_CODE_404,detail="Employee not found",
        )

    db.execute("DELETE FROM employees WHERE id=?", (emp_id,))
