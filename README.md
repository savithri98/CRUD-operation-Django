# Employee Details REST API

A premium, state-of-the-art REST API for managing employee records, built with Django and Django REST Framework.

## Features
- **Strict ID-Based Search**: Search functionality is now restricted specifically to the unique **Employee ID** for precise record retrieval.
- **Premium Frontend**: Responsive dashboard with mesh gradients, glassmorphism, and smooth micro-animations.
- **Upgraded Admin UI**: Professional, dark-themed management dashboard powered by **Django Jazzmin**.
- **RESTful API**: Full CRUD support (Create, Read, Update, Delete).
- **Live Sync**: Frontend automatically updates every 5 seconds to reflect database changes.
- **Currency Support**: All salary values are displayed in Indian Rupees (₹).

## Setup Instructions

### 1. Prerequisites
- Python 3.8+ installed.

### 2. Install Dependencies
```bash
python -m pip install django djangorestframework django-cors-headers django-jazzmin requests
```

### 3. Database & Admin Setup
```bash
python manage.py makemigrations employees
python manage.py migrate
```
**Admin Credentials:**
- **Username**: `admin`
- **Password**: `admin123`

### 4. Run the Application
```bash
python manage.py runserver
```
- **Customer UI**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Admin Dashboard**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Documented API Responses

### 1. Create Employee (POST `/api/employees/`)
**Request:**
```json
{
    "employee_id": "EMP-101",
    "first_name": "Abhishek",
    "last_name": "Mugali",
    "email": "abhishek.m@example.com",
    "designation": "Software Engineer",
    "salary": "75000.00"
}
```
**Response (201 Created):**
```json
{
    "id": 1,
    "employee_id": "EMP-101",
    "first_name": "Abhishek",
    "last_name": "Mugali",
    "email": "abhishek.m@example.com",
    "designation": "Software Engineer",
    "salary": "75000.00",
    "created_at": "2026-02-12T12:00:00.000Z",
    "updated_at": "2026-02-12T12:00:00.000Z"
}
```

### 2. Get All Employees (GET `/api/employees/`)
**Response (200 OK):**
```json
[
    {
        "id": 1,
        "employee_id": "EMP-101",
        "first_name": "Abhishek",
        "last_name": "Mugali",
        "email": "abhishek.m@example.com",
        "designation": "Software Engineer",
        "salary": "75000.00"
    }
]
```

### 3. Search & Error State
- **Found**: Returns the employee details for the matching `employee_id`.
- **Not Found**: Displays "Employee details not available" in the UI.

## Postman Collection
Import the included `employee_api_postman_collection.json` into Postman to test all endpoints instantly.
