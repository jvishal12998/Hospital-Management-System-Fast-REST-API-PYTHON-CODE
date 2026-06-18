import sys
import os
from fastapi import FastAPI, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

# Ensure the hospital_management directory is on the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import engine, Base, get_db
import models
from routers import patients, doctors, appointments

# Automatically create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="CareSync Hospital Management System")

# Configure Jinja2 templates
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# Include API routers
app.include_router(patients.router)
app.include_router(doctors.router)
app.include_router(appointments.router)

@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    patients_list = db.query(models.Patient).all()
    doctors_list = db.query(models.Doctor).all()
    appointments_list = db.query(models.Appointment).all()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "patients": patients_list,
            "doctors": doctors_list,
            "appointments": appointments_list,
        }
    )
