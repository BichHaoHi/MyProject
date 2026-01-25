from fastapi import APIRouter, UploadFile, File
from PIL import Image
import numpy as np
import io

router = APIRouter(prefix="/image", tags=["Image"])

@router.post("/detect-color")
async def detect_color(file: UploadFile = File(...)):
    # đọc ảnh
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # chuyển sang numpy
    img_array = np.array(image)

    # lấy trung bình RGB
    avg_color = img_array.mean(axis=(0, 1))
    r, g, b = avg_color

    # rule-based detect màu
    if r > 200 and g < 100 and b < 100:
        color = "RED"
    elif g > 200 and r < 100:
        color = "GREEN"
    elif b > 200 and r < 100:
        color = "BLUE"
    else:
        color = "MIXED"

    return {
        "dominant_color": color,
        "avg_rgb": {
            "r": int(r),
            "g": int(g),
            "b": int(b)
        }
    }
