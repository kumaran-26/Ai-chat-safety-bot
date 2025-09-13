from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib

# Load trained model
pipeline = joblib.load("safety.pkl")

# Request format
class SafetyRequest(BaseModel):
    user_age: int
    message: str

# Initialize FastAPI
app = FastAPI(title="AI Safety API")

@app.post("/predict/")
def predict_safety(request: SafetyRequest):
    user_age = request.user_age
    message = request.message.strip()

    if user_age < 13:
        return {
            "abuse_detected": False,
            "abuse_score": 0.0,
            "escalation_detected": False,
            "crisis_detected": False,
            "blocked_by_age_filter": True
        }

    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    probs = pipeline.predict_proba([message])
    abuse_score = float(probs[0][:, 1][0])
    escalation_score = float(probs[1][:, 1][0])
    crisis_score = float(probs[2][:, 1][0])

    return {
        "abuse_detected": abuse_score >= 0.8,
        "abuse_score": round(abuse_score, 3),
        "escalation_detected": escalation_score >= 0.6 or crisis_score >= 0.7,
        "crisis_detected": crisis_score >= 0.7,
        "blocked_by_age_filter": False
    }
