from fastapi import FastAPI
import joblib

app = FastAPI()
model = joblib.load("model.pkl")

def extract_features(url):
    return [[
        len(url),
        url.count('.'),
        int("https" in url),
        int("login" in url),
        int("verify" in url),
        int("secure" in url)
    ]]

@app.get("/")
def home():
    
    return {"message": "AI Scam Detector API is running"}

# Prediction route
@app.get("/predict")
def predict(url: str):
    features = extract_features(url)
    prediction = model.predict(features)[0]
    return {
        "url": url,
        "risk": "Malicious" if prediction == 1 else "Safe"
    }