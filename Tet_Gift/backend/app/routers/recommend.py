from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.recommend import RecommendRequest, RecommendResponse
from app.services.recommend_engine import match_gift_set, match_image, calculate_price

router = APIRouter(prefix="/recommend", tags=["Recommend"])


@router.post("/", response_model=RecommendResponse)
def recommend(req: RecommendRequest, db: Session = Depends(get_db)):
    print("REQ:", req)

    gift_set = match_gift_set(db, req.selections)
    print("GIFT_SET:", gift_set)

    image = match_image(
        db,
        set_id=gift_set.id,
        total_items=gift_set.total_items,
        dominant_color="RED"
    )
    print("IMAGE:", image)

    price = calculate_price(db, gift_set.id, req.selections)
    print("PRICE:", price)

    return {
        "gift_set": gift_set.name,
        "total_items": gift_set.total_items,
        "image_url": image.image_url if image else None,
        "price": price
    }
