def risk_score(psychological, physiological, behavioral, trend):

    score = (
        0.35 * psychological +
        0.30 * physiological +
        0.20 * behavioral +
        0.15 * trend
    )

    return round(min(score, 1), 3)


def classify_risk(score):

    if score < 0.3:
        return "LOW"
    elif score < 0.6:
        return "MODERATE"
    else:
        return "HIGH"
    
