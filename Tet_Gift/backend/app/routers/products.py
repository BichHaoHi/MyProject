from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Product, ProductCategory
from app import models

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    return db.query(ProductCategory).all()


@router.get("/")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()