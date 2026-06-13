distress_keywords = {
    "overwhelmed": 0.7,
    "overstimulated": 0.6,
    "hopeless": 0.9,
    "panic": 0.8,
    "exhausted": 0.6,
    "sad": 0.5,
    "angry": 0.5,
    "lonely": 0.7,
    "stressed": 0.6,
    "anxious": 0.7,
    "frustrated": 0.6
}

positive_keywords = {
    "calm": -0.4,
    "relaxed": -0.4,
    "peaceful": -0.5,
    "content": -0.4,
    "happy": -0.3,
    "grateful": -0.4,
    "hopeful": -0.4,
    "supported": -0.5
}

def keyword_score(text):

    text = text.lower()
    score = 0

    for word, weight in distress_keywords.items():
        if word in text:
            score += weight

    for word, weight in positive_keywords.items():
        if word in text:
            score += weight

    score = max(min(score, 1), 0)

    return score