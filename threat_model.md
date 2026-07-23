# Threat Model

## Project Overview

Deep Detect is a publicly deployed FastAPI (Python) web application that classifies uploaded images as "Real" or "AI-Generated" using a TensorFlow/Keras CNN model (TruthLens). The frontend is vanilla HTML/CSS/JS with no user authentication. The model is downloaded from HuggingFace Hub on first launch. The app is deployed on Replit with autoscale, publicly accessible at `https://deepfake-model--anipulijala7.replit.app`.

## Assets

- **Compute resources** — The prediction endpoint runs a CNN inference per request. Uncontrolled access could exhaust CPU/memory.
- **Server availability** — A public endpoint accepting arbitrary file uploads without size limits is a DoS surface.
- **Model integrity** — The Keras model is downloaded from a third-party HuggingFace Hub repo. If that repo is compromised, a malicious model could be loaded.

## Trust Boundaries

- **Browser to API** — All user-supplied content (uploaded images) crosses this boundary. The API must validate size and format before processing.
- **API to HuggingFace Hub** — The model is pulled from an external, third-party controlled repository at startup. If the Hub repo is tampered with, the server loads a malicious artifact.
- **Public / Authenticated** — There is no authentication; the entire surface is public by design. Rate limiting and upload constraints are the only controls.

## Scan Anchors

- **Entry points:** `app.py` — `/api/predict` (file upload + ML inference), `/api/samples`, `/api/quiz`, `/` (static)
- **Highest-risk area:** `/api/predict` — accepts arbitrary binary uploads, passes to PIL then TensorFlow
- **All routes are public** (no auth anywhere)
- **Dev-only:** none — this is a single-tier production app

## Threat Categories

### Denial of Service

The `/api/predict` endpoint accepts file uploads with no enforced size limit. A single request with a multi-gigabyte payload will be fully buffered into memory via `await file.read()` before any validation occurs. Combined with autoscale, repeated large uploads could exhaust instance memory or exhaust request budget. There is also no rate limiting. Required guarantees:
- The server MUST enforce a maximum upload size (e.g., 10 MB) before reading the file body.
- The `/api/predict` endpoint SHOULD have per-IP or global rate limiting.

### Tampering / Supply-Chain

The Keras model is downloaded from `AniPulijala/deep-detect-model` on HuggingFace Hub at each cold start. No hash or signature verification is performed. If the Hub repo is compromised or the repo owner pushes a malicious model, the server will load and execute it. TensorFlow's `load_model` can execute arbitrary Lambda layers and custom code. Required guarantees:
- Model artifacts downloaded from external sources SHOULD be verified against a known-good hash before loading.

### Information Disclosure

Error messages in `/api/predict` are caught generically and return a non-verbose 400. No stack traces are exposed to users. This is handled correctly.

### Elevation of Privilege

No admin surfaces or privilege escalation paths exist in this application. PIL and TensorFlow parsing of attacker-controlled image bytes is the closest concern; PIL has built-in decompression bomb limits (raises `DecompressionBombError` above 2× MAX_IMAGE_PIXELS), which are caught by the broad `except Exception` handler.
