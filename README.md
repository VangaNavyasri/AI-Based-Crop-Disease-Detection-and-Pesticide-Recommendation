# AI-Based Crop Disease Detection and Pesticide Recommendation

A Streamlit website prototype inspired by the supplied screenshot. It includes a dark diagnostic dashboard, architecture selector, image upload, sample directory, result panel, and recommended action plan.

## Run on Windows (VS Code)

1. Install Python 3.10 or newer.
2. Extract this ZIP file.
3. Open the extracted folder in VS Code.
4. Open Terminal → New Terminal.
5. Run:

```bash
py -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

If `py` is not recognized, use `python` instead.

The app opens at `http://localhost:8501`.

## Project files

- `app.py` — Streamlit website.
- `assets/` — generated illustrative sample leaf images.
- `models/` — place your trained model weights here.
- `requirements.txt` — Python dependencies.

## Important model note

This ZIP is a working **front-end academic prototype**, not a trained crop-disease AI model. The sample directory uses preset labels and illustrative confidence values. Uploaded images show a clearly marked placeholder result. To make real predictions, integrate a trained model and its preprocessing/class-label mapping in `app.py`; add the model weights under `models/`.

Pesticide suggestions are intentionally cautious and general. Confirm diagnosis, local registration, crop suitability, label directions, and protective measures with a qualified agricultural extension officer before using any product.
