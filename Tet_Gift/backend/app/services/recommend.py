from sqlalchemy.orm import Session
from app.models import GiftSet, GiftSetImage


def match_gift_set(db: Session, user_items: list[dict]) -> GiftSet | None:
    """
    user_items = [
        {"category": "Banh", "quantity": 3},
        {"category": "Nuoc", "quantity": 2}
    ]
    """

    gift_sets = db.query(GiftSet).all()
    suitable_sets = []

    for gs in gift_sets:
        ok = True

        for user_item in user_items:
            rule = next(
                (
                    item
                    for item in gs.items
                    if item.category.name == user_item["category"]
                ),
                None,
            )

            if not rule or rule.quantity < user_item["quantity"]:
                ok = False
                break

        if ok:
            suitable_sets.append(gs)

    if not suitable_sets:
        return None

    # chọn set nhỏ nhất nhưng đủ
    return min(
        suitable_sets,
        key=lambda s: sum(item.quantity for item in s.items),
    )


def match_image(
    db: Session,
    gift_set_id: int,
    total_items: int,
    dominant_color: str,
) -> str | None:
    image = (
        db.query(GiftSetImage)
        .filter_by(
            set_id=gift_set_id,
            total_items=total_items,
            dominant_color=dominant_color,
        )
        .first()
    )

    if image:
        return image.image_url

    fallback = (
        db.query(GiftSetImage)
        .filter_by(set_id=gift_set_id, total_items=total_items)
        .first()
    )

    return fallback.image_url if fallback else None
