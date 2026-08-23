# SIH 26043 FastAPI Backend Service

Department of Higher & Technical Education, Government of Jharkhand  
Societal Innovation & Nodal HEI Routing Engine (Problem Statement 26043)

---

## 🗄️ Database Architecture & Supabase Migration

The backend uses **SQLAlchemy 2.0** with **Alembic** schema migrations, supporting production **Supabase PostgreSQL** with a seamless local **SQLite** fallback for offline development.

### 1. Supabase PostgreSQL Setup
To connect to a live Supabase PostgreSQL database:
1. Create a project at [https://supabase.com](https://supabase.com).
2. Obtain your PostgreSQL Connection URI from Project Settings ➔ Database (*Transaction / Direct connection string*).
3. Create a `.env` file in `backend/` and set:
   ```env
   DATABASE_URL=postgresql://postgres.xxxx:your_password@aws-0-ap-south-1.pooler.supabase.com:6543/postgres
   USE_SQLITE=false
   ```

### 2. Local SQLite Fallback (Offline Development)
If `DATABASE_URL` is omitted or `USE_SQLITE=true` is set, the system automatically falls back to local SQLite (`sqlite:///./sih_platform.db`):
```env
USE_SQLITE=true
```

---

## 🔄 Alembic Database Migrations

All database models (`users`, `problems`, `projects`, `milestones`, `csr_pledges`) are tracked via Alembic version migrations.

### Run Migrations:
```bash
# Upgrade database to latest schema version
python -m alembic upgrade head

# Autogenerate a new migration revision after model changes
python -m alembic revision --autogenerate -m "Describe schema changes"
```

---

## 🧪 Automated Testing Suite

To execute the automated API test suite across all endpoints:
```bash
python -m pytest tests/ -v
```

### Verified Test Coverage:
1. `test_create_problem_valid_data`: Verifies `POST /api/problems/submit` creates database records with ticket codes (`SIH-JH-XXXX`).
2. `test_create_problem_missing_fields_validation_error`: Ensures missing required payload fields return `HTTP 422 Unprocessable Entity` rather than server crashes.
3. `test_ai_classification_pipeline_output_shape`: Validates zero-shot AI classification engine dictionary shape (`category`, `confidence`, `source`).
4. `test_protected_route_auth_challenge`: Verifies protected endpoints return `401 Unauthorized` without JWT and `200 OK` with valid 2-step OTP Bearer token.

---

## 🚀 Server Startup

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
