from fastapi import APIRouter
from app.database.connection import get_connection
from app.models.employee import EmployeeCreate

router = APIRouter()

@router.get("/")
def root():
    return {"message": "FastAPI connected to MSSQL"}

@router.get("/employees")
def get_employees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Employee")
    rows = cursor.fetchall()

    result = []
    for row in rows:
        result.append({
            "EmployeeID": row[0],
            "FirstName": row[1],
            "LastName": row[2],
            "Salary": row[3],
            "HireDate": str(row[4]),
            "IsValid": int(row[5])
        })

    conn.close()
    cursor.close()
    return result


@router.post("/employees/create")
async def create_employee(employee: EmployeeCreate):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO employee (FirstName, LastName, Salary, HireDate, isvalid)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            employee.FirstName,
            employee.LastName,
            employee.Salary,
            employee.HireDate,
            employee.isvalid   
        )
    )

    conn.commit()
    cursor.close()
    conn.close()

    return {
        "message": "Employee created successfully"
    }


@router.get("/employee/{id}")
def get_employee(id: int):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM Employee WHERE Id = %s"

    cursor.execute(query, (id,))
    row = cursor.fetchone()
    # print(type(row))
    
    if row is None:
        return {"message": "Employee not found"}
    
    employee_detail = {
        "EmployeeID": row[0],
        "FirstName": row[1],
        "LastName": row[2],
        "Salary": row[3],
        "HireDate": str(row[4]),
        "IsValid": int(row[5])
    }
    conn.commit()
    conn.close()
    cursor.close()

    if not employee_detail:
        print("not found the employee in database")

    return employee_detail

@router.delete("/employee/{id}")
def delete_employee(id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM test.employee WHERE Id = %s",
        (id,)
    )

    conn.commit()
    rows_deleted = cursor.rowcount

    cursor.close()
    conn.close()

    if rows_deleted == 0:
        return {"message": "No employee found with this ID"}

    return {"message": "Employee deleted successfully"}