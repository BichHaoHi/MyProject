from fastapi import APIRouter
from app.services.external_api import get_random_joke

router = APIRouter(prefix="/external", tags=["External API"])

@router.get("/joke")
def joke():
    return get_random_joke()

