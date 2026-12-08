# School API

A FastAPI project for managing school courses and their term offerings, with endpoints to create, retrieve, update, and delete courses and offerings.

## Setup

### Prerequisites

- Python 3.11 or newer

Clone the repository:

```bash
git clone https://github.com/JazzySkraps074/school_api.git
cd school_api
```

### Run Python virtual environment

```bash
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install "fastapi[standard]" pytest httpx
```

## Run the API

```bash
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

The development server is available at `http://localhost:8000`:

- Swagger UI: <http://localhost:8000/docs>
- ReDoc: <http://localhost:8000/redoc>
- OpenAPI JSON: <http://localhost:8000/openapi.json>
- Health check: <http://localhost:8000/health>

## Explore the API

| Method | Path | Operation | Successful status |
|---|---|---|---|
| `GET` | `/` | API introduction (public) | `200` |
| `GET` | `/health` | Health check (public) | `200` |
| `GET` | `/courses` | List Courses | `200` |
| `GET` | `/courses/{course_id}` | Get one Course | `200` |
| `POST` | `/courses` | Create a Course | `201` |
| `PUT` | `/courses/{course_id}` | Replace a Course | `200` |
| `DELETE` | `/courses/{course_id}` | Delete a Course | `204` |
| `GET` | `/offerings` | List Offerings | `200` |
| `GET` | `/offerings/{offering_id}` | Get one Offering | `200` |
| `POST` | `/offerings` | Create an Offering | `201` |
| `PUT` | `/offerings/{offering_id}` | Replace an Offering | `200` |
| `DELETE` | `/offerings/{offering_id}` | Delete an Offering | `204` |
| `GET` | `/courses/{course_id}/offerings` | List a Course's Offerings | `200` |

Course fields require a code (1–20 characters), title (1–100), description (up to 500 characters; empty description is allowed). Offering fields require a term (1–20 characters), year (2026 or later), instructor (1-100 characters), and positive `course_id`. Surrounding whitespace is removed, and unknown JSON fields are rejected. Validation errors and invalid inputs return `422`, missing courses or offerings return `404`, and deleting a course that still has offerings returns `409`.

## Run automated tests

Run these commands from the project folder with its virtual environment active:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Run one test level at a time:

```bash
python -m pytest tests/unit
python -m pytest tests/integration
python -m pytest tests/conformance
```

- Unit tests call service functions directly.
- Integration tests use TestClient to exercise API routes.
- The conformance test checks the generated OpenAPI paths and methods.

## Data and Limitations

Courses and offerings are stored in in-memory lists. This keeps the project simple to run, but any records created or changed through the API are lost when the server stops. A future version could use a database to preserve records between runs.

## Project structure

```text
school_api/
├── app/
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── courses.py
│   │   └── offerings.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── courses.py
│   │   └── offerings.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── courses.py
│   │   └── offerings.py
│   ├── __init__.py
│   ├── main.py
│   └── storage.py
├── tests/
│   ├── conformance/
│   │   ├── test_openapi_contract.py
│   ├── integration/
│   │   ├── test_courses.py
│   │   └── test_offerings.py
│   ├── unit/
│   │   ├── test_course_services.py
│   │   └── test_offering_services.py
│   └── conftest.py
├── .gitignore
└── README.md
```
