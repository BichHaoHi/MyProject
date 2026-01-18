from pydantic import BaseModel
from typing import List, Optional

class ProductSelection(BaseModel):
    product_id: int
    quantity: int
    color: str


# -------- REQUEST --------
class SelectionItem(BaseModel):
    category: str
    quantity: int
    color: Optional[str] = None


class RecommendRequest(BaseModel):
    selections: List[SelectionItem]


# -------- RESPONSE --------
class RecommendResponse(BaseModel):
    gift_set: str
    total_items: int
    image_url: str | None
    price: float
