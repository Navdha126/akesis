def behavioral_score(meals_today, alcohol_today, baseline_alcohol,
                     cigarettes_today, baseline_smoking, social_rating):

    # Meal score
    meal_score = max(0, (3 - meals_today) / 3)

    # Alcohol deviation
    alcohol_score = min(alcohol_today / baseline_alcohol, 1) if baseline_alcohol > 0 else 0

    # Smoking deviation
    smoking_score = min(cigarettes_today / baseline_smoking, 1) if baseline_smoking > 0 else 0

    # Social interaction
    social_score = (10 - social_rating) / 10

    # Combine signals
    score = (
        0.35 * meal_score +
        0.25 * alcohol_score +
        0.20 * smoking_score +
        0.20 * social_score
    )

    return round(min(score, 1), 3)