from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class CustomerData(BaseModel):
    age: int
    income: float


@app.post(
    "/predict",
    summary="Predict customer purchase probability",
    description="Returns a prediction indicating whether a customer is likely to make a purchase."
)
def predict(data: CustomerData):
    """
    Customer Purchase Prediction Endpoint

    Accepts customer information and returns
    a purchase prediction.
    """

    probability = min((data.income / 100000) + (data.age / 100), 1.0)

    prediction = (
        "Likely to Purchase"
        if probability >= 0.5
        else "Unlikely to Purchase"
    )

    return {
        "prediction": prediction,
        "purchase_probability": round(probability, 2)
    }

# Server executed using:
# uvicorn main:app --reload

# Tested using PowerShell curl:

# POST /predict
# {
#   "age": 30,
#   "income": 60000
# }

# Response:
# {
#   "prediction": "Likely to Purchase",
#   "purchase_probability": 0.9
# } 
