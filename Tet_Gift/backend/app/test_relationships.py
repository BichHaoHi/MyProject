from app.database import SessionLocal
from app.models import (
    ProductCategory,
    Product,
    GiftSet,
    GiftSetItem,
    GiftSetImage,
    Order
)

db = SessionLocal()

print("===== CATEGORY → PRODUCTS =====")
cat = db.query(ProductCategory).filter_by(name="Banh").first()
print(cat.name)
for p in cat.products:
    print(" -", p.name)

print("\n===== PRODUCT → COLORS =====")
product = db.query(Product).first()
print(product.name)
for c in product.colors:
    print(" -", c.color_name)

print("\n===== GIFT SET → ITEMS =====")
gift_set = db.query(GiftSet).first()
print(gift_set.name)
for item in gift_set.items:
    print(f" - {item.category.name}: {item.quantity}")

print("\n===== GIFT SET → IMAGES =====")
for img in gift_set.images:
    print(img.total_items, img.dominant_color, img.image_url)

db.close()
