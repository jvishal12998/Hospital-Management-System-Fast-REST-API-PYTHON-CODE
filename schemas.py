from pydantic import BaseModel

class PatientBase(BaseModel):
    name: str
    age: int
    disease: str

class PatientCreate(PatientBase):
    pass

class Patient(PatientBase):
    id: int

    class Config:
        orm_mode = True
        from_attributes = True

class DoctorBase(BaseModel):
    name: str
    specialization: str

class DoctorCreate(DoctorBase):
    pass

class Doctor(DoctorBase):
    id: int

    class Config:
        orm_mode = True
        from_attributes = True

class AppointmentBase(BaseModel):
    patient_name: str
    doctor_name: str

class AppointmentCreate(AppointmentBase):
    pass

class Appointment(AppointmentBase):
    id: int

    class Config:
        orm_mode = True
        from_attributes = True
