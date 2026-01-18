from sqlalchemy.orm import Session
from app.models import Product, GiftSet

def calculate_price(
    db: Session,
    gift_set_id: int,
    selected_items: list[dict]
) -> dict:
    gift_set = db.query(GiftSet).get(gift_set_id)
    if not gift_set:
        raise ValueError("Gift set not found")

    product_cost = 0

    for item in selected_items:
        product = db.query(Product).get(item["product_id"])
        if not product:
            continue
        product_cost += product.cost_price * item["quantity"]

    total_price = (
        product_cost
        + gift_set.labor_cost
        + gift_set.packaging_cost
    )

    return {
        "total_price": total_price,
        "breakdown": {
            "product_cost": product_cost,
            "labor_cost": gift_set.labor_cost,
            "packaging_cost": gift_set.packaging_cost
        }
    }