# from fastapi import APIRouter
# from app.database.connection import get_connection
# from app.models.project import NewProject

# router = APIRouter()


# @router.post("/project/create")
# def create_project(project: NewProject):
#     conn = get_connection()
#     cursor = conn.cursor()

#     query = """INSERT INTO projects (projectname, createdby, stardate, enddate)
#                VALUES (?, ?, ?, ?)"""
#     cursor.execute(query,
#                    project.ProjectName,
#                    Project.CreatedBy,
#                    project.StartDate,
#                    project.EndDate)

#     conn.commit()
#     conn.close()
#     return {"message": "new project add successfully"}
