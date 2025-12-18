# Task Flow – Backend

The backend of **Task Flow** is a RESTful API built with **FastAPI** and **MySQL**.
It provides secure authentication, project and task management, and structured APIs to support the frontend application.

---

## Features

### Authentication

* User registration and login
* JWT-based authentication
* Password hashing with bcrypt
* Protected routes using dependencies

### Project Management

* Create projects
* Fetch user-specific projects
* Delete projects (with cascading task deletion)
* Proper ownership checks

### Task Management

* Create tasks within a project
* Update tasks (title, description, status)
* Delete tasks
* Fetch tasks by project
* Status-based task handling (Pending / Completed)

### Architecture & Quality

* Modular FastAPI structure
* SQLAlchemy ORM
* Alembic migrations
* Environment-based configuration
* Middleware for authentication & CORS
* Input validation using Pydantic schemas

---

## Tech Stack

* **Python 3.9+**
* **FastAPI**
* **SQLAlchemy**
* **Alembic**
* **MySQL**
* **Pydantic**
* **JWT (python-jose)**
* **Uvicorn**

---

## Environment Setup

### Clone the repository

```bash
mkdir task-flow-backend
cd task-flow-backend
git clone https://github.com/arsumelahi21/task-flow-backend.git
```

---

### Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file in the root directory:

```env
DB_USER=DB_USER
DB_PASSWORD=DB_PASSWORD
DB_HOST=DB_HOST
DB_PORT=DB_PORT
DB_NAME=DB_NAME

SECRET_KEY=SECRET_KEY
```

> Ensure MySQL is running and the database exists.

---

## Database Setup & Migrations

### Initialize Alembic

```bash
alembic init migrations
```

### Run migrations

```bash
alembic upgrade head
```

This will create all required tables:

* users
* projects
* tasks

---

## Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI automatically provides interactive API docs:

* Swagger UI:

  ```
  http://127.0.0.1:8000/docs
  ```

* ReDoc:

  ```
  http://127.0.0.1:8000/redoc
  ```

---

## Authentication Flow

1. Register a new user
2. Login to receive JWT token
3. Pass token in headers:

   ```
   Authorization: Bearer <token>
   ```
4. Access protected endpoints

---

## Error Handling

* 401 – Unauthorized access
* 404 – Resource not found
* 422 – Validation errors
* Graceful handling of invalid project/task IDs

---

## Design Decisions

* **JWT authentication** for stateless security
* **Relational schema** for data integrity
* **Alembic migrations** for safe schema changes
* **Environment variables** for configuration
* **Clear separation of concerns** (routes, models, schemas)

---
