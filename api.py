import json
import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and recommendations
try:
    model = joblib.load("model.pkl")
    with open("recommendation_data.json") as f:
        recs = json.load(f)
    print("Model and recommendations loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    recs = {}
class InputData(BaseModel):
    N: float
    P: float
    K: float
    temperature: float
    humidity: float
    ph: float
    rainfall: float

@app.post("/predict")
def predict_crop(data: InputData):
    if model is None:
        return {"error": "Model not loaded. Please train the model first."}
    
    # Prepare features in correct order: N, P, K, temperature, humidity, ph, rainfall
    features = [[data.N, data.P, data.K, data.temperature, data.humidity, data.ph, data.rainfall]]
    crop = model.predict(features)[0].lower()

    fertilizer = recs.get(crop, {}).get("fertilizer", "Not available")
    pesticide = recs.get(crop, {}).get("pesticide", "Not available")

    return {
        "predicted_crop": crop,
        "recommended_fertilizer": fertilizer,
        "recommended_pesticide": pesticide
    }

# Schemes endpoint
@app.get("/schemes")
def get_schemes():
    """Get all available government schemes"""
    schemes = [
        {
            "name": "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
            "link": "https://pmkisan.gov.in",
            "objective": "Provide direct income support to small and marginal farmers.",
            "benefits": "₹6,000 per year paid in three equal instalments of ₹2,000.",
            "eligibility": "Land-owning farmers with up to 2 ha (5 acres) of cultivable land; eKYC (Aadhaar + bank account) required.",
            "max_land": 5
        },
        {
            "name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
            "link": "https://pmfby.gov.in",
            "objective": "Crop insurance against natural calamities, pests, and diseases.",
            "benefits": "Premium Rates: Kharif – 2%, Rabi – 1.5%, Horticultural – 5%; remainder subsidized by government.",
            "eligibility": "All farmers growing notified crops in designated areas.",
            "max_land": None
        },
        {
            "name": "Kisan Credit Card (KCC) Scheme",
            "link": "https://pmkisan.gov.in/KCC",
            "objective": "Provide affordable, short-term credit for crop production and agri-needs.",
            "benefits": "Loans up to ₹3 lakh at subsidized interest (around 7% with timely repayment).",
            "eligibility": "All farmers with cultivable land",
            "max_land": None
        },
        {
            "name": "Pradhan Mantri Krishi Sinchai Yojana (PMKSY)",
            "link": "https://pmksy.gov.in",
            "objective": "Enhance irrigation and water use efficiency (More Crop Per Drop).",
            "benefits": "Subsidies for drip and sprinkler systems, micro-irrigation.",
            "eligibility": "Farmers with irrigation needs",
            "max_land": None
        },
        {
            "name": "e-NAM (National Agriculture Market)",
            "link": "https://enam.gov.in",
            "objective": "Integrate agriculture markets across states.",
            "benefits": "Access to transparent, online auctions and better prices.",
            "eligibility": "All farmers",
            "max_land": None
        },
        {
            "name": "Soil Health Card Scheme",
            "link": "https://soilhealth.dac.gov.in",
            "objective": "Promote balanced fertilizer use and soil health.",
            "benefits": "Farmers receive a soil analysis report with crop & fertilizer recommendations.",
            "eligibility": "All farmers",
            "max_land": None
        }
    ]
    return {"schemes": schemes}

class SchemeEligibilityRequest(BaseModel):
    land: float
    income: float
    category: str

@app.post("/schemes/check-eligibility")
def check_scheme_eligibility(data: SchemeEligibilityRequest):
    """Check which schemes a farmer is eligible for"""
    eligible_schemes = []
    
    # Simple eligibility logic (can be expanded)
    schemes = [
        {
            "name": "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
            "link": "https://pmkisan.gov.in",
            "eligible": data.land <= 5
        },
        {
            "name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
            "link": "https://pmfby.gov.in",
            "eligible": True
        },
        {
            "name": "Kisan Credit Card (KCC) Scheme",
            "link": "https://pmkisan.gov.in/KCC",
            "eligible": data.land > 0
        },
        {
            "name": "Pradhan Mantri Krishi Sinchai Yojana (PMKSY)",
            "link": "https://pmksy.gov.in",
            "eligible": data.land > 0
        },
        {
            "name": "e-NAM (National Agriculture Market)",
            "link": "https://enam.gov.in",
            "eligible": True
        },
        {
            "name": "Soil Health Card Scheme",
            "link": "https://soilhealth.dac.gov.in",
            "eligible": True
        }
    ]
    
    eligible_schemes = [s for s in schemes if s["eligible"]]
    
    return {
        "eligible_count": len(eligible_schemes),
        "schemes": eligible_schemes
    }

# Seed prices endpoint
@app.get("/seed-prices")
def get_seed_prices():
    """Get current seed market prices"""
    prices = [
        {"name": "Rice", "category": "Cereals", "price": 45, "unit": "kg", "change": 2.5, "changeType": "up"},
        {"name": "Wheat", "category": "Cereals", "price": 38, "unit": "kg", "change": -1.2, "changeType": "down"},
        {"name": "Maize", "category": "Cereals", "price": 42, "unit": "kg", "change": 0, "changeType": "neutral"},
        {"name": "Chickpea", "category": "Pulses", "price": 85, "unit": "kg", "change": -3.5, "changeType": "down"},
        {"name": "Kidney Beans", "category": "Pulses", "price": 120, "unit": "kg", "change": 5.2, "changeType": "up"},
        {"name": "Pigeon Peas", "category": "Pulses", "price": 95, "unit": "kg", "change": 2.1, "changeType": "up"},
        {"name": "Mung Bean", "category": "Pulses", "price": 78, "unit": "kg", "change": -1.5, "changeType": "down"},
        {"name": "Black Gram", "category": "Pulses", "price": 88, "unit": "kg", "change": 0.8, "changeType": "up"},
        {"name": "Lentil", "category": "Pulses", "price": 92, "unit": "kg", "change": -2.3, "changeType": "down"},
        {"name": "Tomato", "category": "Vegetables", "price": 350, "unit": "100g", "change": 12.5, "changeType": "up"},
        {"name": "Onion", "category": "Vegetables", "price": 180, "unit": "100g", "change": -8.2, "changeType": "down"},
        {"name": "Potato", "category": "Vegetables", "price": 45, "unit": "kg", "change": 3.1, "changeType": "up"},
        {"name": "Groundnut", "category": "Oilseeds", "price": 65, "unit": "kg", "change": 4.2, "changeType": "up"},
        {"name": "Sunflower", "category": "Oilseeds", "price": 95, "unit": "kg", "change": -2.1, "changeType": "down"},
        {"name": "Soybean", "category": "Oilseeds", "price": 72, "unit": "kg", "change": 1.5, "changeType": "up"},
        {"name": "Cotton", "category": "Oilseeds", "price": 125, "unit": "kg", "change": 6.8, "changeType": "up"},
        {"name": "Mango", "category": "Fruits", "price": 25, "unit": "seedling", "change": 0, "changeType": "neutral"},
        {"name": "Banana", "category": "Fruits", "price": 15, "unit": "sucker", "change": 1.2, "changeType": "up"},
        {"name": "Pomegranate", "category": "Fruits", "price": 35, "unit": "seedling", "change": 2.8, "changeType": "up"},
    ]
    
    return {
        "prices": prices,
        "last_updated": "2025-01-15T10:30:00Z",
        "total_crops": len(prices)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
