from fastapi import FastAPI
from app.routes.employees import router as employees_router
# from app.routes.projects import router as projects_router

app = FastAPI(
    title="Document Generator API",
    description="API for generating and updating Word documents with dynamic content from SharePoint templates",
    version="1.0.0"
)

app.include_router(employees_router)
# app.include_router(projects_router)
