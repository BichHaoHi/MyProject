# TẠO DATABASE & TABLE sau khi thiết lập table ở file models
from app.database import engine
from app import models
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routers import products, gift_sets, recommend

app = FastAPI(title="Tet Gift Builder API")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
def startup():
    models.Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "API running 🚀"}

app.include_router(products.router)
app.include_router(gift_sets.router)
app.include_router(recommend.router)