# Deep Detect

A deepfake image detection web app powered by a CNN (TruthLens) trained to classify images as **Real** or **AI-Generated**.

## Stack

- **Backend:** FastAPI + Uvicorn (Python)
- **Frontend:** Vanilla HTML/CSS/JS with a cyberpunk/hacker aesthetic
- **Model:** TruthLens CNN (`deepfake_detector.keras`) downloaded from HuggingFace Hub on first run
- **Python env:** `.venv/` (managed via `uv`)

## How to Run

```bash
source .venv/bin/activate && python app.py
```

The server binds to `0.0.0.0:5000` (or `$PORT` if set).

The model (~160 MB) is downloaded from HuggingFace Hub (`AniPulijala/deep-detect-model`) on the first launch — this takes ~30s. Subsequent starts are fast.

## Features

1. **Analyze tab** — Upload any image (or click a sample) to get a Real/AI-Generated prediction with confidence bars.
2. **Quiz Mode** — 5-question rounds using the sample images; guess Real or AI-Generated and see your score.

## Key Files

| File | Purpose |
|------|---------|
| `app.py` | FastAPI app — `/api/predict`, `/api/samples`, `/api/quiz` |
| `helpers.py` | Image preprocessing + model inference |
| `model_setup.py` | HuggingFace Hub model downloader |
| `model_config.json` | Points to HF Hub repo + filename |
| `class_names.json` | `["Real", "AI-Generated"]` |
| `static/index.html` | Full frontend UI |
| `sample_images/` | 10 labelled sample images (5 Real, 5 AI-Generated) |
| `.venv/` | Python virtual environment |

## User Preferences

- Cyberpunk/hacker visual style (dark green on black, matrix rain, Orbitron font)
