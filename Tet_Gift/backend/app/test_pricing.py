from app.database import SessionLocal
from app.services.pricing import calculate_price

db = SessionLocal()

result = calculate_price(
    db,
    gift_set_id=1,
    selected_items=[
        {"product_id": 1, "quantity": 2},
        {"product_id": 3, "quantity": 1},
    ]
)

print(result)
db.close()