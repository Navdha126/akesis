def physiological_score(sleep_hours, heart_rate, avg_hr, anxiety_level, burnout_level):

    # Sleep score (ideal = 7 hours)
    sleep_score = max(0, (7 - sleep_hours) / 7)

    # Heart rate stress
    hr_score = max(0, heart_rate - avg_hr) / avg_hr

    # Anxiety and burnout normalization
    anxiety_score = anxiety_level / 10
    burnout_score = burnout_level / 10

    # Weighted combination
    score = (
        0.35 * sleep_score +
        0.25 * hr_score +
        0.25 * anxiety_score +
        0.15 * burnout_score
    )

    return round(min(score, 1), 3)