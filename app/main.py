import sqlite3

from app.schemas import EmployeeCreate, EmployeeUpdate
from fastapi import FastAPI, HTTPException, status
from app.database import get_connection, create_table
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request
from pathlib import Path


app = FastAPI(
    title="Employee Management System",
    description="REST API for managing employee records",
    version="1.0.0"
)
BASE_DIR = Path(__file__).resolve().parent.parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

templates = Jinja2Templates(directory=BASE_DIR / "templates")

create_table()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.get("/employees")
def view_employees():
    with get_connection() as connection:
        records = connection.execute(
            "SELECT * FROM employees"
        ).fetchall()

        return [dict(record) for record in records]


@app.post("/employees", status_code=status.HTTP_201_CREATED)
def add_employee(employee: EmployeeCreate):

    try:
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO employees (emp_id, name, department, salary)
                VALUES (?, ?, ?, ?)
                """,
                (
                    employee.emp_id,
                    employee.name,
                    employee.department,
                    employee.salary
                )
            )

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Employee ID already exists"
        )

    return {
        "message": "Employee added successfully",
        "employee": employee
    }

@app.get("/employees/{emp_id}")
def search_employee(emp_id: int):

    with get_connection() as connection:
        record = connection.execute(
            "SELECT * FROM employees WHERE emp_id = ?",
            (emp_id,)
        ).fetchone()

        if record is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return dict(record)
    
@app.put("/employees/{emp_id}")
def update_employee(emp_id: int, employee: EmployeeUpdate):

    with get_connection() as connection:

        existing_employee = connection.execute(
            "SELECT * FROM employees WHERE emp_id = ?",
            (emp_id,)
        ).fetchone()

        if existing_employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.execute(
            """
            UPDATE employees
            SET name = ?, department = ?, salary = ?
            WHERE emp_id = ?
            """,
            (
                employee.name,
                employee.department,
                employee.salary,
                emp_id
            )
        )

    return {"message": "Employee updated successfully"}

@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):

    with get_connection() as connection:

        existing_employee = connection.execute(
            "SELECT * FROM employees WHERE emp_id = ?",
            (emp_id,)
        ).fetchone()

        if existing_employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.execute(
            "DELETE FROM employees WHERE emp_id = ?",
            (emp_id,)
        )

    return {"message": "Employee deleted successfully"}