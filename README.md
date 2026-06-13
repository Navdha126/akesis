# Akesis — Multi-Signal Mental Health Risk Tracker

Akesis is a daily mental-health monitoring system that combines natural-language understanding, physiological and behavioral signals, and longitudinal trend analysis into a single explainable risk score. It is built around four independent scoring engines whose outputs are fused with weighted aggregation, and it uses a fine-tuned transformer for the language component instead of a rule-based lexicon.

> **Note:** Akesis is a personal/portfolio project for exploring applied ML in a wellbeing context. It is not a diagnostic or clinical tool and is not a substitute for professional mental-health support.

## What it does

A user submits a short daily check-in (free-text "how do you feel", sleep, stress, anxiety, burnout, heart rate, meals, and other lifestyle inputs). Akesis returns:

- a **risk score** (0–1) and level (LOW / MODERATE / HIGH),
- an **explainability breakdown** ranking which signals drove the score,
- a **directional trend** showing whether the user's trajectory is improving or worsening over recent check-ins.

## Architecture

Akesis scores each check-in through four engines, then combines them:

| Engine | What it measures | Method |
|--------|------------------|--------|
| Psychological | Emotional state from free text | Fine-tuned DistilBERT (6-way emotion) mapped to a distress score, blended with a keyword lexicon |
| Physiological | Sleep, heart rate, anxiety, burnout | Normalized weighted score |
| Behavioral | Meals, alcohol, smoking, social interaction | Deviation-from-baseline weighted score |
| Trend | Direction of change over recent history | Linear-slope analysis over stored entries |

The four sub-scores are fused in `risk_engine.py` using fixed weights (psychological 0.35, physiological 0.30, behavioral 0.20, trend 0.15), then classified into a risk level.

## The language model

The psychological engine originally used VADER, a rule-based sentiment lexicon that cannot read context. It was replaced with a **DistilBERT model fine-tuned on the `dair-ai/emotion` dataset** (~16k training samples, 6 emotion classes), trained on Google Colab's free T4 GPU.

- **Validation accuracy:** 93.6% (F1 0.936)
- **Held-out test accuracy:** 92.5% (F1 0.924)
- Training: 3 epochs, learning rate 2e-5, batch size 16

The six predicted emotions are mapped onto a 0–1 distress scale (sadness, fear, anger raise distress; joy and love lower it; surprise is neutral), weighted by the model's confidence so uncertain predictions pull toward neutral. The model runs inference locally on CPU.

## Explainability

Rather than returning only a number, Akesis surfaces *why* a score was produced. The `/predict-daily` response includes a `top_factors` list ranking each engine by its contribution (weight × sub-score), so the interface can show, for example, "driven by: psychological (28%), behavioral (18%), physiological (15%)." In a wellbeing context, explaining the reasoning behind a risk flag is treated as a first-class feature.

## Trend analysis

Each check-in is persisted to SQLite. On every prediction, Akesis reads the recent history and computes a **directional** trend: a rising distress trajectory pushes the trend signal above 0.5 (more concern), a falling trajectory pushes it below (improvement). This corrects a common pitfall where an absolute-slope measure would treat improvement and worsening identically.

> **Limitation:** the trend is a linear-slope heuristic and is noisy with only a few entries; it becomes meaningful once roughly a week of history exists.

## Tech stack

- **Backend:** FastAPI, Pydantic
- **ML / NLP:** PyTorch, Hugging Face Transformers (DistilBERT), scikit-learn
- **Storage:** SQLite
- **Frontend:** HTML / CSS / vanilla JavaScript

## Companion experiment: depression classifier

Alongside Akesis, this work includes a standalone supervised-learning study on the public Student Depression Dataset (27,901 samples). Four classifiers — Gradient Boosting, Logistic Regression, Random Forest, and a majority-class baseline — were trained and benchmarked with a stratified train/test split and full preprocessing (categorical encoding, scaling, missing-value handling). Gradient Boosting performed best at 0.85 accuracy / 0.87 F1, validated against the baseline to confirm the models learned real signal. Feature-importance analysis identified academic pressure, financial stress, and reported suicidal ideation as the dominant predictors. *(This classifier is a separate artifact; its feature set differs from Akesis's daily inputs, so the two systems are kept intentionally distinct.)*

## Running locally

Requires Python 3.13, with `torch`, `transformers`, `fastapi`, `uvicorn`, and `scikit-learn` installed in a virtual environment. The fine-tuned model folder (`emotion_model/`) must be present in the project root.

```bash
# from the project root
py -3.13 -m uvicorn app.main:app --reload
```

Then open `index.html` in a browser, or use the interactive API docs at `http://127.0.0.1:8000/docs`.

The emotion model was fine-tuned separately on Google Colab; the resulting model files are loaded locally for inference.

## Repository

`github.com/Navdha126/akesis`