from decimal import Decimal

from sqlalchemy.exc import IntegrityError

from database import SessionLocal
from models import Department, Employee, Project

def create_department(name: str):
    with SessionLocal() as session:
        try:
            department = Department(name=name)
            session.add(department)
            session.commit()
            session.refresh(department)
            return department
        except IntegrityError:
            session.rollback()
            return None


def create_employee(
    name: str,
    salary: Decimal,
    department_id: int | None = None,
):
    with SessionLocal() as session:
        try:
            employee = Employee(
                name=name,
                salary=salary,
                department_id=department_id,
            )
            session.add(employee)
            session.commit()
            session.refresh(employee)
            return employee
        except IntegrityError:
            session.rollback()
            return None


def create_project(
    name: str,
    budget: Decimal,
    employee_id: int | None = None,
):
    with SessionLocal() as session:
        try:
            project = Project(
                name=name,
                budget=budget,
                employee_id=employee_id,
            )
            session.add(project)
            session.commit()
            session.refresh(project)
            return project
        except IntegrityError:
            session.rollback()
            return None



with SessionLocal() as session:
    department = Department(name="Development")

    employee = Employee(
        name="Anna Petrova",
        salary=Decimal("150000.00"),
    )

    project = Project(
        name="Mobile App",
        budget=Decimal("900000.00"),
    )

    department.employees.append(employee)
    employee.projects.append(project)

    session.add(department)
    session.commit()