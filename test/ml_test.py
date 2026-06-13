import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from trend_engine import overall_trend
from psychological_score import psychological_score
from physiological_engine import physiological_score
from behavioral_engine import behavioral_score
from risk_engine import risk_score, classify_risk

# --- Psychological (uses the fine-tuned transformer) ---
text = "I feel overwhelmed and exhausted today."
psych = psychological_score(text)
print("Psychological Score:", psych)

# --- Physiological (matches the real signature) ---
phys = physiological_score(
    sleep_hours=4,
    heart_rate=105,
    avg_hr=75,
    anxiety_level=8,
    burnout_level=7
)
print("Physiological Score:", phys)

# --- Behavioral ---
behav = behavioral_score(
    meals_today=1,
    alcohol_today=3,
    baseline_alcohol=1,
    cigarettes_today=4,
    baseline_smoking=2,
    social_rating=3
)
print("Behavioral Score:", behav)

# --- Trend (directional, over simulated history) ---
psych_history = [0.2,0.3,0.4,0.5,0.5,0.6,0.6,0.7,0.7,0.75,0.76,0.77,0.78,0.8]
phys_history  = [0.3,0.35,0.4,0.45,0.5,0.5,0.52,0.53,0.55,0.56,0.57,0.58,0.59,0.6]
behav_history = [0.4,0.45,0.5,0.55,0.6,0.6,0.65,0.7,0.75,0.78,0.8,0.82,0.83,0.85]
trend = overall_trend(psych_history, phys_history, behav_history)
print("Trend Score:", trend)

# --- Final risk ---
final_score = risk_score(psych, phys, behav, trend)
print("Final Risk Score:", final_score)
print("Risk Level:", classify_risk(final_score))