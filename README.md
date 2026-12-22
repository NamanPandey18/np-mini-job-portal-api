# np-mini-job-portal-api
A RESTful Job Portal API built with FastAPI, Python, MySQL, SQLAlchemy and JWT Authentication. Supports user registration, login, role-based access, job management, and job applications. Includes secure password hashing, input validation, and application status tracking.

# 💼 Mini Job Portal API

### 🚀 A RESTful Job Portal Backend built with Python and FastAPI

A backend application that connects recruiters and job applicants through a secure API. Recruiters can manage job postings, while applicants can explore opportunities and track their applications.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql" />
  <img src="https://img.shields.io/badge/SQLAlchemy-ORM-red?logo=sqlalchemy" />
  <img src="https://img.shields.io/badge/JWT-Authentication-black?logo=jsonwebtokens" />
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest" />
</p>

---

## ✨ Features

### 🔐 Authentication & Security
- User registration and login.
- JWT-based authentication.
- Secure password hashing using Argon2.
- Role-based authorization (Recruiter & Applicant).

### 👨‍💼 Recruiter Features
- Create new job postings.
- View and manage posted jobs.
- Update and delete job listings.
- View applications received for jobs.
- Accept or reject applications.

### 👨‍🎓 Applicant Features
- Browse all available jobs.
- View individual job details.
- Apply for jobs.
- Prevent duplicate applications.
- Track submitted applications and their status.

### ⚙️ Backend Features
- RESTful API architecture.
- MySQL database integration.
- SQLAlchemy ORM.
- Pydantic request validation.
- HTTP exception handling.
- Basic API testing with Pytest.

---

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| 🐍 Python | Programming Language |
| ⚡ FastAPI | Backend Framework |
| 🗄️ MySQL | Database |
| 🔗 SQLAlchemy | ORM |
| 📋 Pydantic | Data Validation |
| 🔑 PyJWT | Authentication |
| 🔒 pwdlib (Argon2) | Password Hashing |

---

## 📁 Project Structure

```text
mini-job-portal-api/
│
├── appp/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── model.py
│   └── schemas.py
│
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1️⃣ Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd mini-job-portal-api
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 3️⃣ Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Configure Environment Variables

Create a `.env` file in the root directory:

```env
DATABASE_URL=mysql+pymysql://username:password@localhost/job_portal
SECRET_KEY=your_secret_key
```

Replace the credentials with your own MySQL database details and secret key.

### 6️⃣ Run the Application

```bash
python -m uvicorn appp.main:app --reload
```

---

## 📖 API Documentation

Once the server is running, explore and test the API through interactive documentation.

| Documentation | URL |
|---|---|
| 📘 Swagger UI | http://127.0.0.1:8000/docs |
| 📗 ReDoc | http://127.0.0.1:8000/redoc |

---

## 🧪 Run Tests

Execute the available test cases using:

```bash
python -m pytest -v
```

---

## 🎯 Learning Outcomes

Building this project helped me gain practical experience with:

- REST API development using FastAPI.
- Database design and integration with MySQL.
- SQLAlchemy ORM and CRUD operations.
- JWT authentication and role-based authorization.
- Secure password hashing.
- Request validation and exception handling.
- Basic API testing using Pytest.

---

## 👨‍💻 Developer - Naman Pandey(np)
**Developed as a hands-on backend development project.**

⭐ If you find this project useful, consider giving it a star!
