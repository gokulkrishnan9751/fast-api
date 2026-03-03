from pydantic import BaseModel


class NewProject(BaseModel):
    ProjectName: str
    createdby: int
    StartDate: str
    EndtDate: str
