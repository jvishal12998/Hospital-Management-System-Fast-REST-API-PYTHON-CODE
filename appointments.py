from fastapi import APIRouter

router = APIRouter()

@router.get("/appointments")
def get_appointments():
    return [{"id": 1, "patient": "John", "doctor": "Dr. Priya"}]