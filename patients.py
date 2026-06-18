from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session
from database import get_db
from models import Patient

router = APIRouter()

# Show patients
@router.get("/patients")
def get_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()

# Add patient (simple form style)
@router.post("/patients/add")
def add_patient(
    name: str = Form(...),
    age: int = Form(...),
    disease: str = Form(...),
    db: Session = Depends(get_db)
):
    patient = Patient(name=name, age=age, disease=disease)
    db.add(patient)
    db.commit()
    return {"message": "Patient added"}