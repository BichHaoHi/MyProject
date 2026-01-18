from sqlalchemy.orm import Session
from app import models


def match_gift_set(db: Session, selections):
    total_required = sum(item.quantity for item in selections)

    gift_sets = db.query(models.GiftSet).all()

    best_set = None
    min_extra = 9999

    for s in gift_sets:
        items = db.query(models.GiftSetItem).filter_by(set_id=s.id).all()
        set_total = sum(i.quantity for i in items)

        if set_total >= total_required:
            extra = set_total - total_required
            if extra < min_extra:
                min_extra = extra
                best_set = s
                best_set.total_items = set_total

    return best_set


def match_image(db, set_id, total_items, dominant_color):
    image = (
        db.query(models.GiftSetImage)
        .filter_by(
            set_id=set_id,
            total_items=total_items,
            dominant_color=dominant_color,
        )
        .first()
    )

    if image:
        return image

    # fallback theo total_items
    return (
        db.query(models.GiftSetImage)
        .filter_by(set_id=set_id, total_items=total_items)
        .first()
    )


def calculate_price(db: Session, set_id: int, selections):
    total = 0

    for item in selections:
        products = (
            db.query(models.Product)
            .join(models.ProductCategory)
            .filter(models.ProductCategory.name == item.category)
            .limit(item.quantity)
            .all()
        )

        for p in products:
            total += p.cost_price

    gift_set = db.query(models.GiftSet).get(set_id)
    total += gift_set.labor_cost + gift_set.packaging_cost

    return total
