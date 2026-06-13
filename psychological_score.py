from sentiment_engine import get_sentiment_score
from keyword_engine import keyword_score

def psychological_score(text):

    distress = get_sentiment_score(text)
    keyword = keyword_score(text)

    if distress < 0.2 and keyword > 0:
        score = 0.5 * distress + 0.5 * keyword
    else:
        score = 0.7 * distress + 0.3 * keyword

    return round(score, 3)