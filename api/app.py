from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd
import os
import sys
import hashlib
import math
import zxcvbn

# Add project root to path so we can import src modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.features import extract_features
from src.evaluation import entropy_only_predict

app = FastAPI(title="Password Risk Assessment API")

# Configure CORS -> Allow React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For production, change to specific frontend domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Models
try:
    rf_model = joblib.load('rf_model.pkl')
    print("Random Forest model initialized successfully.")
except Exception as e:
    print(f"Failed to load RF Model: {e}")
    rf_model = None

class PasswordRequest(BaseModel):
    password: str

def get_recommendations(features, entropy_pred, rf_pred):
    suggestions = []
    if features['length'] < 10:
        suggestions.append("Increase length to at least 10 characters.")
    if features['num_uppercase'] == 0:
        suggestions.append("Add uppercase letters to increase complexity.")
    if features['num_specials'] == 0:
        suggestions.append("Include special symbols (e.g. !@#$) to prevent dictionary attacks.")
    if features['num_digits'] == 0:
        suggestions.append("Add numeric digits.")
    if features['sequential_count'] > 0:
        suggestions.append("Avoid predictable keyboard sequences (like '123' or 'qwerty').")
    if features['repetition_count'] > 0:
        suggestions.append("Avoid repeating characters (like 'aa' or '11').")
        
    return suggestions

def label_to_text(label):
    if label == 0: return "Weak"
    elif label == 1: return "Medium"
    else: return "Strong"

def estimate_crack_time(entropy):
    # Very basic estimation: 2^entropy guesses. Assume 100 billion guesses per second (10^11).
    guesses = 2 ** entropy
    seconds = guesses / (10**11)
    
    if seconds < 60: return "Instant"
    elif seconds < 3600: return f"{int(seconds/60)} Minutes"
    elif seconds < 86400: return f"{int(seconds/3600)} Hours"
    elif seconds < 31536000: return f"{int(seconds/86400)} Days"
    elif seconds < 3153600000: return f"{int(seconds/31536000)} Years"
    else: return "Centuries"

@app.post("/api/assess")
def assess_password(req: PasswordRequest):
    password = req.password
    
    # 1. Extract Features
    features = extract_features(password)
    
    # 2. Prepare Data for ML
    feature_cols = ['length', 'num_lowercase', 'num_uppercase', 'num_digits', 
                    'num_specials', 'shannon_entropy', 'space_entropy', 
                    'repetition_count', 'sequential_count', 'unique_chars']
    
    feature_values = {k: [features.get(k, 0)] for k in feature_cols}
    features_df = pd.DataFrame(feature_values)
    
    # 3. Evaluate Rule-Based Entropy
    entropy_pred = entropy_only_predict(features['space_entropy'])
    
    # 4. Evaluate ML
    rf_pred = None
    if rf_model:
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            rf_pred = int(rf_model.predict(features_df)[0])
            
    final_pred = rf_pred if rf_pred is not None else entropy_pred
    
    recommendations = get_recommendations(features, entropy_pred, rf_pred)
    
    # Generate Cybersecurity Intelligence Metrics
    md5_hash = hashlib.md5(password.encode()).hexdigest()
    sha256_hash = hashlib.sha256(password.encode()).hexdigest()
    
    # Advanced Zxcvbn Heuristics
    zx_result = zxcvbn.zxcvbn(password)
    crack_times = zx_result.get('crack_times_display', {})
    
    if final_pred == 0: threat_level = "CRITICAL (DEFCON 1)"
    elif final_pred == 1: threat_level = "ELEVATED (DEFCON 3)"
    else: threat_level = "SECURE (DEFCON 5)"

    return {
        "password": password,
        "cyber_metrics": {
            "md5_signature": md5_hash,
            "sha256_signature": sha256_hash,
            "threat_classification": threat_level,
            "zxcvbn": {
                "score": zx_result.get('score', 0),
                "offline_slow_hashing": crack_times.get('offline_slow_hashing_1e4_per_second', 'Unknown'),
                "offline_fast_hashing": crack_times.get('offline_fast_hashing_1e10_per_second', 'Unknown'),
                "online_throttled": crack_times.get('online_throttling_100_per_hour', 'Unknown'),
                "patterns_found": len(zx_result.get('sequence', []))
            }
        },
        "structural_features": features,
        "predictions": {
            "entropy": label_to_text(entropy_pred),
            "machine_learning": label_to_text(rf_pred) if rf_pred is not None else "Model Unvailable",
            "hybrid_score": final_pred,
            "hybrid_label": label_to_text(final_pred)
        },
        "discrepancy_detected": (rf_pred is not None and rf_pred < entropy_pred),
        "recommendations": recommendations,
        "sequence_details": [
            {"pattern": match.get("pattern", "Unknown"), "token": match.get("token", "")} 
            for match in zx_result.get('sequence', [])
        ]
    }

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "ml_model_loaded": rf_model is not None}
