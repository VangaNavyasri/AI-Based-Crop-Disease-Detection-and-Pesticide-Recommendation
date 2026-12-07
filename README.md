# AI-Based Crop Disease Detection and Pesticide Recommendation

A Streamlit website prototype inspired by the supplied screenshot. It includes a dark diagnostic dashboard, architecture selector, image upload, sample directory, result panel, and recommended action plan.
# AI-Based Crop Disease Detection and Pesticide Recommendation

## About the Project
This project is an AI-powered web application that detects crop diseases using plant leaf images and recommends suitable pesticides and preventive measures. It uses Deep Learning and Convolutional Neural Networks (CNN) to identify diseases and support farmers in making better agricultural decisions.

## Objectives
- Detect crop diseases from leaf images.
- Identify the disease using an AI model.
- Recommend suitable pesticides and treatments.
- Provide preventive measures to protect crops.
- Support smart and sustainable agriculture.

## Technologies Used
- Python
- Streamlit
- TensorFlow / Keras
- CNN (Convolutional Neural Network)
- HTML and CSS
- NumPy
- Pillow

## Key Features
- Upload plant leaf images.
- Detect diseases using an AI model.
- Display predicted disease names.
- Provide pesticide recommendations.
- Suggest preventive measures.
- User-friendly web interface.

## How to Run the Project

1. Clone the repository.
2. Install the required dependencies.
3. Run the Streamlit application.

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Domain
Artificial Intelligence, Machine Learning, Deep Learning, and Smart Agriculture.

## Expected Outcome
The application helps identify crop diseases quickly and provides relevant treatment suggestions, helping farmers reduce crop damage and improve agricultural productivity.

## Future Enhancements
- Support for more crop varieties.
- Multilingual support.
- Mobile application integration.
- Improved disease prediction accuracy.
- Weather-based disease monitoring.

## Developed By
AI-Based Crop Disease Detection and Pesticide Recommendation Project.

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
