# Employee Management REST API

This repository contains a **FastAPI-based Employee Management REST API**, built as part of the **Habot Python Backend Developer Hiring Assignment**.

The project demonstrates **RESTful API design**, **JWT-based authentication**, **CRUD operations**, **pagination**, **filtering**, and **both unit & integration testing**.

---

## 📁 Project Structure

```
employee_api/
├── app/
│   ├── main.py                  # FastAPI app entry point (auth + employee routes)
│   ├── constants.py             # Constants & status codes
│   ├── db_handler.py            # SQLite DB helper
│   ├── db_generate.py           # DB table creation
│   ├── helper_main.py           # Business logic (CRUD)
│   ├── utils.py                 # JWT utilities
|   |__ test_eplopyee.py         # Test file
│   └── auth/
│       └── auth_router.py       # Authentication route
├── employees.db                 # SQLite database file
├── requirements.txt             # Project dependencies
└── README.md                    # Project documentation
---

## 🚀 Features

- JWT-based authentication
- Secure CRUD APIs for employee management
- Email validation and uniqueness check
- Pagination (10 records per page)
- Filtering by department and role
- Proper HTTP status codes and error handling
- Unit tests (FastAPI TestClient)
- Integration tests (live local server)

---

## 🧱 Tech Stack

- Python 3.10+
- FastAPI
- SQLite
- PyJWT
- Pytest
- Requests (for integration tests)

---

## 🔐 Authentication

### Generate Access Token

**Endpoint**
```

POST /auth/token

````

**Request Body**
```json
{
  "username": "admin",
  "password": "admin"
}
````

**Response**

```json
{
  "access_token": "<JWT_TOKEN>"
}
```

Use this token in all protected APIs:

```
Authorization: Bearer <JWT_TOKEN>
```

---

## 👤 Employee APIs

| Method | Endpoint             | Description                           |
| ------ | -------------------- | ------------------------------------- |
| POST   | /api/employees/      | Create employee                       |
| GET    | /api/employees/      | List employees (pagination & filters) |
| GET    | /api/employees/{id}/ | Get employee by ID                    |
| PUT    | /api/employees/{id}/ | Update employee                       |
| DELETE | /api/employees/{id}/ | Delete employee                       |

---

## 📄 Pagination & Filtering

* Pagination:

```
GET /api/employees/?page=2
```

* Filtering:

```
GET /api/employees/?department=HR
GET /api/employees/?role=Manager
```

---

## ▶️ Running the Application

### 1️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Start the server

```bash
uvicorn app.main:app --reload
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Testing

#### (server must be running)

```bash
pytest .\test_employee_live.py
```

---

## ⚠️ Error Handling

| Scenario         | Status Code      |
| ---------------- | ---------------- |
| Validation error | 400 Bad Request  |
| Unauthorized     | 401 Unauthorized |
| Not found        | 404 Not Found    |
| Delete success   | 204 No Content   |



## 👨‍💻 Author

**Nikhil Hubballi**
Python Backend Developer
