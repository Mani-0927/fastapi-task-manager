# FastAPI Task Manager CRUD Backend

A robust, structured Task Manager REST API built with Python, FastAPI, and SQLAlchemy (SQLite). This project is designed with intermediate-level architecture separating concerns across configurations, database models, request/response validation schemas, business logic, endpoints, and integration tests.

## Features

- **Layered Architecture**: Decoupled models, schemas, and routes.
- **RESTful Endpoints**: Full CRUD operations for managing tasks.
- **Advanced Query Support**:
  - Pagination (`page`, `size` limit queries) returning structured metadata.
  - Task completion filtration (completed vs. pending).
  - Case-insensitive keyword search on task titles and descriptions.
- **Data Validation & Typing**: Robust request validation and serialized responses via Pydantic v2.
- **Testing**: Automated integration tests utilizing `pytest` and an isolated, in-memory SQLite database.
- **CORS Configured**: Ready to integrate with frontend applications.

---

## Directory Structure

```text
fastApiCode/
│
├── app/
│   ├── __init__.py
│   ├── main.py             # FastAPI App startup, CORS & router registrations
│   ├── config.py           # Pydantic Settings configuration manager
│   ├── database.py         # SQLAlchemy engine, session maker, get_db dependency
│   │
│   ├── models/             # Database ORM models
│   │   ├── __init__.py
│   │   └── task.py
│   │
│   ├── schemas/            # Pydantic request/response models
│   │   ├── __init__.py
│   │   └── task.py
│   │
│   ├── crud/               # Reusable database operations layer
│   │   ├── __init__.py
│   │   └── task.py
│   │
│   └── api/                # API Endpoints
│       ├── __init__.py
│       └── v1/
│           ├── __init__.py
│           ├── api.py      # Combines sub-routers
│           └── endpoints/
│               ├── __init__.py
│               └── tasks.py
│
├── tests/                  # Pytest test suite
│   ├── __init__.py
│   ├── conftest.py         # Database overriding & test client fixtures
│   └── test_tasks.py       # Integration tests
│
├── .env.example            # Environment variables example
├── .env                    # Configured environment variables (ignored in version control)
├── requirements.txt        # Python package dependencies
└── README.md               # Project documentation
```

---

## Installation & Setup

1. **Clone or navigate to the project directory**:
   ```bash
   cd fastApiCode
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**:
   - **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure Environment Variables**:
   Copy `.env.example` to `.env` and tweak any values if necessary:
   ```bash
   cp .env.example .env
   ```

---

## Running the Application

Start the development server using Uvicorn:
```bash
uvicorn app.main:app --reload
```

Once running, the API will be available at `http://127.0.0.1:8000`.
- **Interactive Swagger Documentation**: `http://127.0.0.1:8000/docs`
- **ReDoc Alternative Documentation**: `http://127.0.0.1:8000/redoc`

---

## Testing

Run the automated integration tests using Pytest:
```bash
python -m pytest
```
Tests are configured in `tests/conftest.py` to automatically execute against an isolated, in-memory SQLite database, leaving your development database (`tasks.db`) completely unaffected.

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **GET** | `/` | API health check & description |
| **POST** | `/api/v1/tasks/` | Create a new task |
| **GET** | `/api/v1/tasks/` | List tasks (supports pagination, search, & completed status filter) |
| **GET** | `/api/v1/tasks/{id}` | Get details of a specific task |
| **PUT** | `/api/v1/tasks/{id}` | Update a specific task |
| **DELETE** | `/api/v1/tasks/{id}` | Delete a specific task |
