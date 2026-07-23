import os
import io
import json
import base64
import random
from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
import numpy as np
from PIL import Image
import uvicorn

# ── Load model ─────────────────────────────────────────────────────────────────
import model_setup
import tensorflow as tf

print("Loading model…")
model = tf.keras.models.load_model(model_setup.paths["deepfake_detector.keras"])
print("Model loaded ✓")

with open("class_names.json") as f:
    CLASS_NAMES = json.load(f)

# ── Sample images index ────────────────────────────────────────────────────────
SAMPLE_DIR = Path("sample_images")
SAMPLE_FILES = sorted(SAMPLE_DIR.glob("*.png"))

def image_to_b64(path: Path) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def get_true_label(filename: str) -> str:
    name = Path(filename).stem.lower()
    if name.startswith("ai-generated") or name.startswith("ai_generated"):
        return "AI-Generated"
    return "Real"

# ── FastAPI app ────────────────────────────────────────────────────────────────
app = FastAPI(title="Deep Detect")

from helpers import preprocess, predict

@app.post("/api/predict")
async def predict_endpoint(file: UploadFile = File(...)):
    contents = await file.read()
    try:
        image = Image.open(io.BytesIO(contents)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file")
    
    label, scores = predict(model, image, tuple(CLASS_NAMES))
    return JSONResponse({
        "label": label,
        "scores": scores,
        "confidence": max(scores.values())
    })

@app.get("/api/samples")
def get_samples():
    samples = []
    for p in SAMPLE_FILES:
        samples.append({
            "filename": p.name,
            "true_label": get_true_label(p.name),
            "data": image_to_b64(p)
        })
    return JSONResponse(samples)

@app.get("/api/quiz")
def get_quiz(count: int = 5):
    pool = list(SAMPLE_FILES)
    random.shuffle(pool)
    chosen = pool[:min(count, len(pool))]
    quiz = []
    for p in chosen:
        quiz.append({
            "id": p.name,
            "true_label": get_true_label(p.name),
            "data": image_to_b64(p)
        })
    return JSONResponse(quiz)

@app.get("/")
def index():
    return FileResponse("static/index.html")

app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    uvicorn.run(app, host="0.0.0.0", port=port)
