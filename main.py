from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2
from pydantic import BaseModel

# ✅ FIRST create app
app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Database connection
def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="hospital_management",
        user="postgres",
        password="123456"
    )


# Home route
@app.get("/")
def home():
    return {"message": "Hospital Management System API is running"}


# Test DB
@app.get("/test-db")
def test_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients;")
    data = cursor.fetchall()
    conn.close()
    return {"data": data}


# Request model
class Patient(BaseModel):
    full_name: str
    age: int
    gender: str
    phone: str
    address: str
    blood_group: str

@app.post("/add-patient")
def add_patient(patient: Patient):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO patients (full_name, age, gender, phone, address, blood_group)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            patient.full_name,
            patient.age,
            patient.gender,
            patient.phone,
            patient.address,
            patient.blood_group
        ))

        conn.commit()
        cursor.close()
        conn.close()

        return {"message": "Patient added successfully"}

    except Exception as e:
        return {"error": str(e)}
    
@app.get("/patients")
def get_patients():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM patients;")
        data = cursor.fetchall()

        cursor.close()
        conn.close()

        return {"data": data}

    except Exception as e:
        return {"error": str(e)}

@app.delete("/delete-patient/{patient_id}")
def delete_patient(patient_id: int):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM patients WHERE patient_id = %s", (patient_id,))
        conn.commit()

        cursor.close()
        conn.close()

        return {"message": "Patient deleted successfully"}

    except Exception as e:
        return {"error": str(e)}
    
@app.put("/update-patient/{patient_id}")
def update_patient(patient_id: int, patient: Patient):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        query = """
        UPDATE patients
        SET full_name=%s, age=%s, gender=%s, phone=%s, address=%s, blood_group=%s
        WHERE patient_id=%s
        """

        cursor.execute(query, (
            patient.full_name,
            patient.age,
            patient.gender,
            patient.phone,
            patient.address,
            patient.blood_group,
            patient_id
        ))

        conn.commit()
        cursor.close()
        conn.close()

        return {"message": "Patient updated successfully"}

    except Exception as e:
        return {"error": str(e)}