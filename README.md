# Employee Details REST API

A premium, state-of-the-art REST API for managing employee records, built with Django and Django REST Framework.

## Features
- **Premium Frontend**: Responsive dashboard with mesh gradients, glassmorphism, and micro-animations.
- **RESTful API**: Full CRUD support (Create, Read, Update, Delete).
- **Admin Panel**: Centralized management via Django Admin.
- **Live Sync**: Frontend automatically updates every 5 seconds.
- **Real-time Search**: Instant client-side filtering.
- **Currency Support**: All salary values are displayed in Indian Rupees (₹).

## Setup Instructions

### 1. Prerequisites
- Python 3.8+ installed.

### 2. Install Dependencies
```bash
python -m pip install django djangorestframework django-cors-headers requests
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
    "first_name": "Abhishek",
    "last_name": "Mugali",
    "email": "abhishek.m@example.com",
    "designation": "Software Engineer",
    "salary": "75000.00",
    "created_at": "2026-02-12T11:30:00.000Z",
    "updated_at": "2026-02-12T11:30:00.000Z"
}
```

### 2. Get All Employees (GET `/api/employees/`)
**Response (200 OK):**
```json
[
    {
        "id": 1,
        "first_name": "Abhishek",
        "last_name": "Mugali",
        "email": "abhishek.m@example.com",
        "designation": "Software Engineer",
        "salary": "75000.00"
    }
]
```

### 3. Update Employee (PATCH `/api/employees/1/`)
**Request:**
```json
{
    "salary": "85000.00"
}
```
**Response (200 OK):**
```json
{
    "id": 1,
    "first_name": "Abhishek",
    "last_name": "Mugali",
    "salary": "85000.00",
    "updated_at": "2026-02-12T11:35:00.000Z"
}
```

## Postman Collection
Import the included `employee_api_postman_collection.json` into Postman to test all endpoints instantly.
