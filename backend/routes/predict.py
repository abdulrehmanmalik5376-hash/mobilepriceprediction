from fastapi import APIRouter
from backend.schemas import MobileInput
from backend.utils import predict_mobile_price

router = APIRouter()

@router.post("/predict")
def predict(data: MobileInput):

    price = predict_mobile_price(data)

    return {
        "success": True,
        "brand": data.brand,
        "model": data.model,
        "predicted_price": price
    }