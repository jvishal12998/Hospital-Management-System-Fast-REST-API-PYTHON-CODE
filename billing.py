from fastapi import APIRouter

router = APIRouter()

@router.get("/billing")
def billing():
    return {"total": 5000, "status": "paid"}