# Document Generator API

FastAPI application connected to MSSQL Server for managing employees and projects.

## Project Structure

```
fastapi/
├── .env                         # Database connection settings
├── main.py                      # Application entry point
├── readme.md
├── requirements.txt
├── app/
│   ├── __init__.py              # FastAPI app creation & router registration
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py          # Environment variable loading
│   ├── database/
│   │   ├── __init__.py
│   │   └── connection.py        # MSSQL connection helper
│   ├── models/
│   │   ├── __init__.py
│   │   ├── employee.py          # EmployeeCreate schema
│   │   └── project.py           # NewProject schema
│   └── routes/
│       ├── __init__.py
│       ├── employees.py         # Employee CRUD endpoints
│       └── projects.py          # Project endpoints
└── virtual_environment/         # Python virtual environment
```

## Setup

```bash
python -m venv virtual_environment
virtual_environment\Scripts\Activate.ps1   # PowerShell
virtual_environment\Scripts\activate.bat   # Command Prompt
pip install -r requirements.txt
```

## Run

```bash
python main.py
# or
uvicorn app:app --reload
```

The API will be available at `http://127.0.0.1:8000`.  
Interactive docs at `http://127.0.0.1:8000/docs`.