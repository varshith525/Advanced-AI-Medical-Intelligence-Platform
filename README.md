# 🩺 Advanced AI Medical Intelligence Platform

An AI-powered web application for chest X-ray analysis that detects diseases using Deep Learning, generates explainable AI visualizations with Grad-CAM, and produces AI-assisted medical reports using Google's Gemini API.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-DeepLearning-orange)
![GitHub](https://img.shields.io/badge/GitHub-Repository-black)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# 📌 Features

- 🧠 AI-powered Chest X-ray Disease Detection
- 🔥 Grad-CAM Explainable AI Heatmaps
- 🤖 AI-generated Medical Reports using Gemini
- 📊 Interactive Dashboard
- 📈 Prediction Analytics
- 📜 Prediction History
- ⚙️ User Settings
- 💻 Responsive User Interface
- ⚡ FastAPI Backend
- 🧠 TensorFlow Deep Learning Model

---

# 🏗️ Project Architecture

```
                User
                  │
                  ▼
         HTML • CSS • JavaScript
                  │
                  ▼
             FastAPI Backend
                  │
      ┌───────────┼────────────┐
      │           │            │
      ▼           ▼            ▼
TensorFlow     Grad-CAM     Gemini AI
   Model      Visualization   Reports
      │
      ▼
  Prediction Result
```

---

# 📂 Project Structure

```
Advanced-AI-Medical-Intelligence-Platform/
│
├── backend/
│   ├── main.py
│   ├── gemini.py
│   └── check_models.py
│
├── frontend/
│   ├── dashboard.html
│   ├── scan.html
│   ├── history.html
│   ├── analytics.html
│   ├── reports.html
│   ├── settings.html
│   ├── css/
│   └── js/
│
├── models/
│   └── model.keras
│
├── static/
│   ├── images/
│   └── icons/
│
├── utils/
│
├── app.py
├── predict.py
├── gradcam.py
├── evaluate_model.py
├── train_model.py
├── requirements.txt
└── README.md
```

---

# 🛠️ Tech Stack

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- FastAPI
- Python

### AI & Machine Learning

- TensorFlow
- Keras
- Grad-CAM
- OpenCV
- NumPy

### AI Report Generation

- Google Gemini API

### Database

- SQLite

### Version Control

- Git
- GitHub
- Git LFS

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/varshith525/Advanced-AI-Medical-Intelligence-Platform.git

cd Advanced-AI-Medical-Intelligence-Platform
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run Backend

```bash
python app.py
```

or

```bash
uvicorn backend.main:app --reload
```

---

Open in browser

```
http://127.0.0.1:8000
```

---

# 🧠 Model Information

Model Architecture:

- EfficientNetB0
- TensorFlow / Keras

Capabilities:

- Chest X-ray Classification
- Pneumonia Detection
- Explainable Predictions using Grad-CAM

---

# 📊 Workflow

```
Upload Chest X-ray
        │
        ▼
Image Preprocessing
        │
        ▼
TensorFlow Model Prediction
        │
        ▼
Disease Classification
        │
        ▼
Grad-CAM Heatmap
        │
        ▼
Gemini AI Report Generation
        │
        ▼
Dashboard & History
```

---

# 📸 Screenshots

## Dashboard

(Add Screenshot Here)

---

## Scan Page

(Add Screenshot Here)

---

## Prediction Result

(Add Screenshot Here)

---

## Analytics

(Add Screenshot Here)

---

## Reports

(Add Screenshot Here)

---

# 🎯 Future Improvements

- Multi-Disease Detection
- User Authentication
- Doctor Portal
- Cloud Deployment
- Patient Management
- PDF Report Export
- Email Report Sharing
- Mobile Application

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push

```bash
git push origin feature-name
```
