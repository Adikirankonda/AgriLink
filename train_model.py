import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import json

print("=" * 50)
print("CROP RECOMMENDATION MODEL TRAINING")
print("=" * 50)

# Load Crop Dataset
print("\n[1/5] Loading dataset...")
try:
    data = pd.read_csv("Crop_recommendation.csv")
    print(f"✓ Dataset loaded: {len(data)} rows, {len(data.columns)} columns")
    print(f"  Columns: {list(data.columns)}")
except FileNotFoundError:
    print("✗ Error: Crop_recommendation.csv not found!")
    exit(1)

# Check for required columns
required_cols = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall", "label"]
missing_cols = [col for col in required_cols if col not in data.columns]
if missing_cols:
    print(f"✗ Error: Missing columns: {missing_cols}")
    exit(1)

# Inputs (Features) and Output (Labels)
print("\n[2/5] Preparing features and labels...")
X = data[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
y = data["label"]
print(f"✓ Features shape: {X.shape}")
print(f"✓ Unique crops: {y.nunique()} ({', '.join(sorted(y.unique()[:5]))}...)")

# Split Data
print("\n[3/5] Splitting data (80% train, 20% test)...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"✓ Training samples: {len(X_train)}")
print(f"✓ Test samples: {len(X_test)}")

# Train Model
print("\n[4/5] Training Random Forest Classifier...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("✓ Model trained successfully!")

# Accuracy Check
print("\n[5/5] Evaluating model...")
pred = model.predict(X_test)
accuracy = accuracy_score(y_test, pred)
print(f"\n{'='*50}")
print(f"MODEL ACCURACY: {round(accuracy*100, 2)}%")
print(f"{'='*50}")

# Print classification report
print("\nClassification Report:")
print(classification_report(y_test, pred))

# Save model
print("\n[SAVING] Saving model to model.pkl...")
joblib.dump(model, "model.pkl")
print("✓ Model saved successfully!")

# Note: Recommendations are already in recommendation_data.json
print("\n✓ Training complete! Model ready for predictions.")
print("\nTo use the model:")
print("  1. Run: python api.py (for FastAPI)")
print("  2. Or: python app.py (for Flask)")
print("  3. Open crop.html in browser")
