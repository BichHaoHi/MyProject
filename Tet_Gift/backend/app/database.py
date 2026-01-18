# Thiết lập SQLLite
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# Base CHỈ ĐƯỢC KHAI BÁO Ở database.py
# models.py CHỈ IMPORT Base TỪ database
# Chạy khởi tạo db: uvicorn app.main:app --reload

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
