# explain.py — surfaces which signals drove the risk score
# Weights mirror risk_engine.py so there's a single source of truth.
_WEIGHTS = {
    "psychological": 0.35,
    "physiological": 0.30,
    "behavioral": 0.20,
    "trend": 0.15,
}

def explain_factors(psych, phys, behav, trend):
    """Return sub-scores ranked by contribution (weight x score)."""
    contributions = {
        "psychological": round(_WEIGHTS["psychological"] * psych, 3),
        "physiological": round(_WEIGHTS["physiological"] * phys, 3),
        "behavioral": round(_WEIGHTS["behavioral"] * behav, 3),
        "trend": round(_WEIGHTS["trend"] * trend, 3),
    }
    ranked = sorted(contributions.items(), key=lambda kv: kv[1], reverse=True)
    return [{"factor": k, "contribution": v} for k, v in ranked]