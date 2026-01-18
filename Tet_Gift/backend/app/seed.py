from sqlalchemy.orm import Session

from app.database import SessionLocal, engine
from app import models


def seed_categories(db: Session):
    categories = [
        {"name": "Banh", "is_required": True},
        {"name": "Nuoc", "is_required": True},
        {"name": "Keo", "is_required": False},
        {"name": "Socola", "is_required": False},
    ]

    for c in categories:
        if not db.query(models.ProductCategory).filter_by(name=c["name"]).first():
            db.add(models.ProductCategory(**c))
    db.commit()


def seed_products(db: Session):
    categories = {c.name: c.id for c in db.query(models.ProductCategory).all()}

    products = [
        {"name": "Banh Choco Pie", "category": "Banh", "cost_price": 12000},
        {"name": "Banh AFC", "category": "Banh", "cost_price": 10000},
        {"name": "Coca Cola Lon", "category": "Nuoc", "cost_price": 8000},
        {"name": "Pepsi Lon", "category": "Nuoc", "cost_price": 7500},
        {"name": "Keo Dua", "category": "Keo", "cost_price": 5000},
    ]

    for p in products:
        exists = db.query(models.Product).filter_by(name=p["name"]).first()
        if not exists:
            db.add(
                models.Product(
                    name=p["name"],
                    category_id=categories[p["category"]],
                    cost_price=p["cost_price"],
                )
            )
    db.commit()


def seed_colors(db: Session):
    products = db.query(models.Product).all()

    colors = [
        {"color_name": "Red", "image_url": "/images/red.png"},
        {"color_name": "Yellow", "image_url": "/images/yellow.png"},
        {"color_name": "Blue", "image_url": "/images/blue.png"},
        {"color_name": "Green", "image_url": "/images/green.png"},
    ]

    for product in products:
        for c in colors:
            exists = (
                db.query(models.ProductColor)
                .filter_by(product_id=product.id, color_name=c["color_name"])
                .first()
            )
            if not exists:
                db.add(
                    models.ProductColor(
                        product_id=product.id,
                        color_name=c["color_name"],
                        image_url=c["image_url"],
                    )
                )
    db.commit()


def seed_gift_sets(db: Session):
    sets = [
        {"name": "Set Mini", "labor_cost": 10000, "packaging_cost": 5000},
        {"name": "Set Standard", "labor_cost": 15000, "packaging_cost": 7000},
        {"name": "Set Premium", "labor_cost": 25000, "packaging_cost": 10000},
    ]

    for s in sets:
        if not db.query(models.GiftSet).filter_by(name=s["name"]).first():
            db.add(models.GiftSet(**s))
    db.commit()


def seed_gift_set_items(db: Session):
    categories = {c.name: c.id for c in db.query(models.ProductCategory).all()}
    gift_sets = {s.name: s.id for s in db.query(models.GiftSet).all()}

    mapping = {
        "Set Mini": [
            ("Banh", 2),
            ("Nuoc", 1),
        ],
        "Set Standard": [
            ("Banh", 3),
            ("Nuoc", 2),
        ],
        "Set Premium": [
            ("Banh", 5),
            ("Nuoc", 3),
            ("Keo", 2),
        ],
    }

    for set_name, items in mapping.items():
        for category, qty in items:
            exists = (
                db.query(models.GiftSetItem)
                .filter_by(
                    set_id=gift_sets[set_name],
                    category_id=categories[category],
                )
                .first()
            )
            if not exists:
                db.add(
                    models.GiftSetItem(
                        set_id=gift_sets[set_name],
                        category_id=categories[category],
                        quantity=qty,
                    )
                )
    db.commit()


def seed_gift_set_images(db: Session):
    gift_sets = db.query(models.GiftSet).all()

    images = [
        {
            "total_items": 3,
            "dominant_color": "Red",
            "image_url": "/sets/mini_red.png",
        },
        {
            "total_items": 5,
            "dominant_color": "Yellow",
            "image_url": "/sets/standard_yellow.png",
        },
        {
            "total_items": 10,
            "dominant_color": "Red",
            "image_url": "/sets/premium_red.png",
        },
    ]

    for s in gift_sets:
        for img in images:
            exists = (
                db.query(models.GiftSetImage)
                .filter_by(
                    set_id=s.id,
                    total_items=img["total_items"],
                    dominant_color=img["dominant_color"],
                )
                .first()
            )
            if not exists:
                db.add(
                    models.GiftSetImage(
                        set_id=s.id,
                        total_items=img["total_items"],
                        dominant_color=img["dominant_color"],
                        image_url=img["image_url"],
                    )
                )
    db.commit()


def run_seed():
    db = SessionLocal()
    try:
        seed_categories(db)
        seed_products(db)
        seed_colors(db)
        seed_gift_sets(db)
        seed_gift_set_items(db)
        seed_gift_set_images(db)
        print("✅ Seed data completed successfully")
    finally:
        db.close()


if __name__ == "__main__":
    models.Base.metadata.create_all(bind=engine)
    run_seed()

# Để insert data vào app.db -> python -m app.seed 

def run_seed():
    db = SessionLocal()
    try:
        print("📂 DB URL:", engine.url)
        seed_categories(db)
        seed_products(db)
        seed_colors(db)
        seed_gift_sets(db)
        seed_gift_set_items(db)
        seed_gift_set_images(db)
        print("✅ Seed data completed successfully")
    finally:
        db.close()