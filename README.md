# Hospital Management System

A full-stack Hospital Management System built using FastAPI, PostgreSQL, and HTML/CSS/JavaScript.

## Features
- Add Patient
- View Patients
- Edit Patient
- Delete Patient

## Tech Stack
- Backend: FastAPI
- Database: PostgreSQL
- Frontend: HTML, CSS, JavaScript

## How to Run

1. Install dependencies:
pip install fastapi uvicorn psycopg2-binary

2. Run server:
python -m uvicorn main:app --reload

3. Open frontend:
Open index.html in browser

## API Endpoints
- GET /patients
- POST /add-patient
- PUT /update-patient/{id}
- DELETE /delete-patient/{id}

## Author
Harsha