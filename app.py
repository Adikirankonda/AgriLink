import pandas as pd
from flask import Flask, render_template, jsonify, request
import joblib
import json

app = Flask(__name__)

# Load model and recommendations when server starts
try:
    model = joblib.load("model.pkl")
    with open("recommendation_data.json") as f:
        recs = json.load(f)
    model_loaded = True
    print("Model loaded successfully!")
except Exception as e:
    model = None
    recs = {}
    model_loaded = False
    print(f"Error loading model: {e}")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if not model_loaded:
        return jsonify({"error": "Model not loaded. Please train the model first."}), 500

    try:
        data = request.get_json()
        # Prepare features: N, P, K, temperature, humidity, ph, rainfall
        features = [[
            data.get("N"),
            data.get("P"),
            data.get("K"),
            data.get("temperature"),
            data.get("humidity"),
            data.get("ph"),
            data.get("rainfall")
        ]]
        
        crop = model.predict(features)[0].lower()
        fertilizer = recs.get(crop, {}).get("fertilizer", "Not available")
        pesticide = recs.get(crop, {}).get("pesticide", "Not available")

        return jsonify({
            "predicted_crop": crop,
            "recommended_fertilizer": fertilizer,
            "recommended_pesticide": pesticide
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)