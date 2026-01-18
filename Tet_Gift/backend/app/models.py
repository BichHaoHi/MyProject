# Chứa các class tương ứng với các bảng dữ liệu của db
from app.database import Base # import base tu database
from sqlalchemy import (
    Column, Integer, String, Boolean,
    Float, ForeignKey, DateTime
)
from sqlalchemy.orm import relationship
from datetime import datetime

class ProductCategory(Base):
    __tablename__ = "product_categories"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    is_required = Column(Boolean, default=False)

    products = relationship("Product", back_populates="category")
    gift_set_items = relationship("GiftSetItem", back_populates="category")

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    category_id = Column(Integer, ForeignKey("product_categories.id"))
    cost_price = Column(Float)
    status = Column(Boolean, default=True)

    category = relationship("ProductCategory", back_populates="products")
    colors = relationship("ProductColor", back_populates="product")
    order_items = relationship("OrderItem", back_populates="product")

class ProductColor(Base):
    __tablename__ = "product_colors"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    color_name = Column(String)
    image_url = Column(String)

    product = relationship("Product", back_populates="colors")

class GiftSet(Base):
    __tablename__ = "gift_sets"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    labor_cost = Column(Float)
    packaging_cost = Column(Float)

    items = relationship("GiftSetItem", back_populates="gift_set")
    images = relationship("GiftSetImage", back_populates="gift_set")

class GiftSetItem(Base):
    __tablename__ = "gift_set_items"

    id = Column(Integer, primary_key=True)
    set_id = Column(Integer, ForeignKey("gift_sets.id"))
    category_id = Column(Integer, ForeignKey("product_categories.id"))
    quantity = Column(Integer)

    gift_set = relationship("GiftSet", back_populates="items")
    category = relationship("ProductCategory", back_populates="gift_set_items")

class GiftSetImage(Base):
    __tablename__ = "gift_set_images"

    id = Column(Integer, primary_key=True)
    set_id = Column(Integer, ForeignKey("gift_sets.id"))
    total_items = Column(Integer)
    dominant_color = Column(String)
    image_url = Column(String)

    gift_set = relationship("GiftSet", back_populates="images")

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    total_price = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    customer = Column(String)
    phone = Column(String)
    adress = Column(String)

    items = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    color = Column(String)
    quantity = Column(Integer)

    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")

# Sau đó import các table vào main.py
# from app.database import engine
# from app.models import Base