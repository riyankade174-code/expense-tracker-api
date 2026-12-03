# Expense Tracker REST API

A secure, RESTful backend API built with **Python**, **Django**, and **Django REST Framework (DRF)** that allows users to register, authenticate via tokens, and manage their personal daily expenses.

## 🚀 Features
- **User Authentication:** Secure User Registration & Login using Token-Based Authentication.
- **Expense Management (CRUD):** Create, Read, Update, and Delete personal expenses.
- **Data Privacy:** Users can only view and modify their own expense records.
- **Categorization:** Organize expenses by category (e.g., Food, Travel, Bills, Shopping).

## 🛠️ Tech Stack
- **Backend:** Python, Django, Django REST Framework
- **Database:** SQLite
- **Authentication:** DRF Token Authentication

## 📌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/register/` | Register a new user & get an auth token |
| `POST` | `/api/login/` | Login with credentials & retrieve token |
| `GET` | `/api/expenses/` | List all expenses of the logged-in user |
| `POST` | `/api/expenses/` | Add a new expense record |
| `PUT/DELETE` | `/api/expenses/<id>/` | Update or delete a specific expense |

## ⚙️ Local Setup
```bash
git clone https://github.com
cd expense-tracker-api
python -m venv venv
venv\Scripts\activate
pip install django djangorestframework
python manage.py migrate
python manage.py runserver
```
