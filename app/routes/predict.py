from fastapi import APIRouter
from psychological_score import psychological_score
from physiological_engine import physiological_score
from behavioral_engine import behavioral_score
from risk_engine import risk_score
from trend_engine import trend_score
from db import init_db, save_entry, get_recent_entries
from explain import explain_factors
from pydantic import BaseModel

router = APIRouter()
init_db()  # ensure table exists on startup


class UserInput(BaseModel):
    meals_today: int
    alcohol_today: int
    cigarettes_today: int
    sleep_hours: float
    stress_level: int
    social_rating: int
    text: str
    heart_rate: int
    anxiety_level: int
    burnout_level: int


@router.post("/predict-daily")
def predict(data: UserInput):
    psych = psychological_score(data.text)

    avg_hr = data.heart_rate  # simple assumption
    phys = physiological_score(
        data.sleep_hours, data.heart_rate, avg_hr,
        data.anxiety_level, data.burnout_level
    )

    behav = behavioral_score(
        data.meals_today, data.alcohol_today, baseline_alcohol=2,
        cigarettes_today=data.cigarettes_today, baseline_smoking=5,
        social_rating=data.social_rating
    )

    # Live trend from stored history (uses final_score of past entries)
    history = get_recent_entries(limit=7)
    if len(history) >= 2:
        past_finals = [row[3] for row in history]  # final_score column
        trend = trend_score(past_finals)
    else:
        trend = 0.5  # not enough history yet -> neutral

    final = risk_score(psych, phys, behav, trend)

    if final < 0.25:
        level = "LOW"
    elif final < 0.45:
        level = "MODERATE"
    else:
        level = "HIGH"

    # Persist this entry so future trends have data
    save_entry(psych, phys, behav, final, level)

    # Explainability: what drove the score
    top_factors = explain_factors(psych, phys, behav, trend)

    # Weekly direction (rising/falling) for the UI
    weekly = [row[3] for row in get_recent_entries(limit=7)]

    return {
        "psychological": psych,
        "physiological": phys,
        "behavioral": behav,
        "trend": trend,
        "final_score": final,
        "risk_level": level,
        "top_factors": top_factors,
        "weekly_scores": weekly,
    }