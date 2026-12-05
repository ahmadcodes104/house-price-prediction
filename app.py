from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pickle
import numpy as np


with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

with open('encoders.pkl', 'rb') as f:
    encoders = pickle.load(f)


app = FastAPI(
    title="Pakistan House Price Predictor",
    description="Predicts house prices in Pakistan using ML",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


class HouseFeatures(BaseModel):
    property_type : str   # e.g. "House", "Flat"
    location      : str   # e.g. "DHA Defence"
    city          : str   # e.g. "Lahore"
    baths         : int   # e.g. 2
    bedrooms      : int   # e.g. 3
    Total_Area    : float # e.g. 2000.0


@app.get("/")
def home():
    return {"message": "Pakistan House Price Predictor API is Running!"}

# ============================================================
# STEP 5: PREDICT ROUTE
# ============================================================
@app.post("/predict")
def predict(data: HouseFeatures):
    try:
        # Encode categorical inputs
        property_type_encoded = encoders['property_type'].transform([data.property_type])[0]
        location_encoded      = encoders['location'].transform([data.location])[0]
        city_encoded          = encoders['city'].transform([data.city])[0]

        # Build input array (same order as training)
        features = np.array([[
            property_type_encoded,
            location_encoded,
            city_encoded,
            data.baths,
            data.bedrooms,
            data.Total_Area
        ]])

        
        features_scaled = scaler.transform(features)

        
        predicted_price = model.predict(features_scaled)[0]

        return {
            "status"         : "success",
            "predicted_price": f"{predicted_price:,.0f} PKR",
            "price_numeric"  : round(predicted_price, 2)
        }

    except ValueError as e:
        return {
            "status": "error",
            "message": f"Invalid input value: {str(e)}"
        }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)