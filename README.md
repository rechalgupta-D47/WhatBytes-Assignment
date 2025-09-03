# Healthcare Backend (Django + DRF + PostgreSQL + JWT)

This is a simple and clean backend project built with **Django**, **Django REST Framework (DRF)**, **PostgreSQL**, and **JWT authentication**.
It can be used as a starter template for healthcare-related applications.

---

## What’s Inside?

* **Django 5 + DRF** for building APIs
* **PostgreSQL** database (configured through `.env`)
* **JWT (JSON Web Tokens)** for secure login and authentication
* Models for **Patients**, **Doctors**, and their **relationships**
* Only the creator of a patient can update or delete that patient
* Ready-to-use browsable API interface from DRF

---

## Setup Guide

1. **Create your `.env` file** (copy the sample):

   ```bash
   cp .env.example .env
   ```

2. **Set up virtual environment & install dependencies:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # For Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Apply database migrations:**

   ```bash
   python manage.py migrate
   ```

4. **(Optional) Create an admin user:**

   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server:**

   ```bash
   python manage.py runserver
   ```

---

## API Endpoints (Base path: `/api/`)

### 🔑 Authentication

* `POST /api/auth/register/` → Create a new user
* `POST /api/auth/login/` → Get `access` and `refresh` tokens
* `POST /api/auth/refresh/` → Refresh the access token

### 🧑 Patients *(Login required)*

* `POST /api/patients/` → Add a new patient
* `GET /api/patients/` → List only your patients
* `GET /api/patients/{id}/` → Get details of one patient
* `PUT /api/patients/{id}/` → Update patient (only if you created it)
* `DELETE /api/patients/{id}/` → Delete patient (only if you created it)

### 👨‍⚕️ Doctors *(Login required for add/update/delete)*

* `POST /api/doctors/` → Add a doctor
* `GET /api/doctors/` → View all doctors
* `GET /api/doctors/{id}/` → View doctor details
* `PUT /api/doctors/{id}/` → Update doctor (if you created it)
* `DELETE /api/doctors/{id}/` → Remove doctor (if you created it)

### 🔗 Patient–Doctor Mapping *(Login required)*

* `POST /api/mappings/` → Link a doctor to a patient
* `GET /api/mappings/` → See all links (filter by `?patient=ID`)
* `GET /api/mappings/{patient_id}/` → See all doctors for one patient
* `DELETE /api/mappings/{id}/` → Remove a mapping

---

## Example Usage

```bash
# Register a user
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com","password":"Pass@1234"}'

# Login and get token
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"alice@example.com","password":"Pass@1234"}'

# Create a doctor (replace TOKEN with your access token)
curl -X POST http://127.0.0.1:8000/api/doctors/ \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name":"Dr. Smith","specialization":"Cardiology","email":"smith@hosp.com"}'
```

---

## Important Points

* **Patients** → Only the person who creates a patient can update or delete it.
* **Doctors** → Visible to all, but only the creator (or admin) can modify or delete.
* **Mappings** → A patient and doctor can be linked only once.

---

## Project Structure

```
healthcare_backend/
  api/         # App with models, views, serializers
  project/     # Django project config
  manage.py    # Entry point
  requirements.txt
  .env / .env.example
```