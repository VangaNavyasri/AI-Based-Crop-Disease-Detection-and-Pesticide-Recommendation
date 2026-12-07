# 🌱 AI-Based Crop Disease Detection and Pesticide Recommendation

## 1. Project Overview

The **AI-Based Crop Disease Detection and Pesticide Recommendation** system is a web-based application designed to help farmers identify crop diseases and obtain relevant pesticide recommendations.

The project aims to support agricultural development by using image processing, Artificial Intelligence, and Machine Learning concepts.

Users can upload crop leaf images through an easy-to-use web interface and access disease-related information and recommendations supported by the application's implemented features.

**Note:** This repository currently contains a prototype and does not include trained model weights. Actual AI-based disease classification requires trained model weights.

## 2. Domain

- Agriculture Technology (AgriTech)
- Artificial Intelligence (AI)
- Machine Learning (ML)
- Deep Learning
- Computer Vision

## 3. Objectives

- Help identify crop diseases using leaf images.
- Provide disease-related information.
- Suggest suitable pesticide recommendations where supported.
- Promote awareness of crop health.
- Develop an accessible and user-friendly agricultural application.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| TensorFlow | Deep learning framework |
| HTML | Web page structure |
| CSS | User interface styling |
| GitHub | Source code management |

## 5. Features

- User-friendly web interface.
- Crop leaf image upload.
- Image handling and processing.
- Disease information and recommendations.
- Agricultural support information.

*Features requiring a trained model depend on the availability and integration of trained model weights.*

## 6. Project Structure

```text
AI-Crop-Disease-Detection/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── model/
│   └── (trained model weights, when available)
│
├── assets/
│   └── (project images and resources)
│
└── tests/
    └── (automated test files)
```

The structure above describes the intended organization. Only include folders and files that actually exist in the repository.

## 7. Installation and Execution

### Prerequisites

- Python 3.10 or a compatible version.
- pip package manager.
- Git.
- Internet connection for installing dependencies.

### Step 1: Clone the Repository

```bash
git clone https://github.com/VangaNavyasri/AI-Based-Crop-Disease-Detection-and-Pesticide-Recommendation.git
```

### Step 2: Navigate to the Project Folder

```bash
cd AI-Based-Crop-Disease-Detection-and-Pesticide-Recommendation
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 8. Testing

Testing is important to verify the functionality and reliability of the application.

### Automated Testing

The project can use Python's Pytest framework for automated testing.

Install Pytest:

```bash
pip install pytest
```

Run the tests:

```bash
pytest -v
```

### Suggested Test Cases

| Test Case | Expected Result |
|---|---|
| Application startup | Application launches successfully |
| Valid image upload | Image is accepted |
| Invalid file upload | Invalid file is handled appropriately |
| Image processing | Image is processed correctly |
| Disease prediction | Prediction is returned when trained weights are integrated |
| Recommendation display | Recommendation is displayed when supported |

**Testing status:** Automated test results should be recorded after executing the tests. No test pass results are claimed until they have been verified.

## 9. AI Tools Used

### A. AI Technologies Intended for the Product

- TensorFlow: Deep learning framework.
- Computer Vision: Crop leaf image analysis.
- CNN (Convolutional Neural Network): Intended approach for image-based disease classification.

The repository currently does not include trained model weights, so trained-model inference is not yet available.

### B. AI Tools Used During Development

- ChatGPT: Assistance with project planning, Python code development, debugging, documentation, and understanding implementation concepts.

## 10. Team Members

| Name | Role |
|---|---|
|Leela Raparthi   | git hub Developer and Team Lead|
| Navya Sri Vanga | Project Developer|

Add the names and roles of other team members if applicable.

## 11. Future Enhancements

- Integrate a properly trained crop disease classification model.
- Support multiple crop varieties.
- Improve prediction accuracy through model training and validation.
- Provide multilingual support for farmers.
- Expand pesticide recommendations using verified agricultural guidance.
- Develop a mobile-friendly interface.

## 12. Conclusion

The AI-Based Crop Disease Detection and Pesticide Recommendation project aims to combine agriculture and Artificial Intelligence to support farmers in identifying crop diseases and accessing relevant agricultural recommendations.

The current implementation is a prototype, with trained model integration identified as an important next step.

## 13. Repository Link

GitHub Repository:

https://github.com/VangaNavyasri/AI-Based-Crop-Disease-Detection-and-Pesticide-Recommendation

---

**Project Title:** AI-Based Crop Disease Detection and Pesticide Recommendation  
**Domain:** Agriculture and Artificial Intelligence  
**Programming Language:** Python  
**Framework:** Streamlit
