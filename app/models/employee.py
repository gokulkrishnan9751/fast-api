from pydantic import BaseModel
from datetime import date

class EmployeeCreate(BaseModel):
    FirstName: str
    LastName: str
    Salary: float
    HireDate: date
    isvalid: bool