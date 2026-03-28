from fastapi import FastAPI
import joblib

app = FastAPI()

# Load model + vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")


@app.get("/")
def home():
    return {"message": "AI Scam Detector is running 🚀"}


@app.get("/predict")
def predict(url: str):
    url = url.lower().strip()

    # Convert URL to features
    url_vector = vectorizer.transform([url])

    # Predict
    prediction = model.predict(url_vector)[0]
    probability = model.predict_proba(url_vector)[0][1]

    return {
        "url": url,
        "risk": "Scam" if prediction == 1 else "Safe",
        "confidence": float(probability)
    }