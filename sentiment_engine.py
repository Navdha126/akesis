# sentiment_engine.py — fine-tuned DistilBERT emotion model
# Replaces the previous VADER-based sentiment with a transformer that
# reads emotional context. Exposes the same get_sentiment_score(text)
# interface, so psychological_score.py needs no changes.

from transformers import pipeline
import os

# Load the fine-tuned model once at import (not per-call — loading is the slow part)
_MODEL_PATH = os.path.join(os.path.dirname(__file__), "emotion_model")
_classifier = pipeline(
    "text-classification",
    model=_MODEL_PATH,
    tokenizer=_MODEL_PATH,
    device=-1,  # CPU; your laptop has no GPU
)

# Map each emotion to a distress weight (0 = no distress, 1 = high distress)
_DISTRESS_WEIGHTS = {
    "sadness": 0.9,
    "fear":    0.85,
    "anger":   0.75,
    "surprise": 0.4,   # neutral-ish; surprise can go either way
    "love":    0.1,
    "joy":     0.0,
}

def get_sentiment_score(text):
    """Return a distress score in [0, 1] for the given text.
    Higher = more distress. Weighted by the model's confidence so an
    uncertain prediction pulls toward neutral (0.5)."""
    if not text or not text.strip():
        return 0.5  # no input -> neutral

    result = _classifier(text)[0]
    emotion = result["label"]
    confidence = result["score"]

    base = _DISTRESS_WEIGHTS.get(emotion, 0.5)

    # Blend toward neutral when the model isn't confident
    distress = confidence * base + (1 - confidence) * 0.5

    return round(distress, 3)