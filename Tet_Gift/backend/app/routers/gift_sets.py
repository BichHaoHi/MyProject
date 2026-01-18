from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import GiftSet

router = APIRouter(prefix="/gift-sets", tags=["Gift Sets"])

@router.get("/")
def get_gift_sets(db: Session = Depends(get_db)):
    return db.query(GiftSet).all()