from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database import engine
from app import models

from app.routers import products, gift_sets, recommend, image, external

app = FastAPI(title="Tet Gift Builder API")

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Create tables
@app.on_event("startup")
def startup():
    models.Base.metadata.create_all(bind=engine)

# Root
@app.get("/")
def root():
    return {"message": "API running 🚀"}

# Routers
app.include_router(products.router)
app.include_router(gift_sets.router)
app.include_router(recommend.router)
app.include_router(image.router)
app.include_router(external.router)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
