# 🩺 Advanced AI Medical Intelligence Platform

An AI-powered web application for **Chest X-ray Disease Detection** using **Deep Learning**, **Grad-CAM Explainable AI**, and **Google Gemini AI** for generating intelligent medical reports.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-DeepLearning-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# 🌟 Features

- 🧠 AI-powered Chest X-ray Disease Detection
- 🔥 Grad-CAM Explainable AI Heatmap Visualization
- 🤖 AI-generated Medical Reports using Google Gemini
- 📊 Analytics Dashboard
- 📜 Prediction History
- ⚙️ User Settings
- 💾 SQLite Database Integration
- ⚡ FastAPI Backend
- 💻 Responsive User Interface

---

# 🏗️ System Architecture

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
├── screenshots/
│   ├── dashboard.png
│   ├── scan.png
│   ├── history.png
│   ├── analytics.png
│   ├── reports.png
│   └── settings.png
│
├── static/
├── utils/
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
- EfficientNetB0
- Grad-CAM
- OpenCV
- NumPy

### AI Integration
- Google Gemini API

### Database
- SQLite

### Tools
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

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run the Backend

```bash
uvicorn backend.main:app --reload
```

or

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:8000
```

API Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 🧠 AI Model

**Architecture**

- EfficientNetB0
- TensorFlow / Keras

**Capabilities**

- Chest X-ray Classification
- Disease Prediction
- Explainable AI using Grad-CAM
- AI-powered Medical Report Generation

---

# 📊 Workflow

```
Upload Chest X-ray
        │
        ▼
Image Preprocessing
        │
        ▼
TensorFlow Prediction
        │
        ▼
Disease Classification
        │
        ▼
Grad-CAM Visualization
        │
        ▼
Gemini AI Report Generation
        │
        ▼
History & Analytics
```

---

# 📸 Application Screenshots

## 🏠 Dashboard

![Dashboard](screenshots/dashboard.png)

---

## 🔍 Scan Page

![Scan Page](screenshots/scan.png)

---

## 📜 Prediction History

![History](screenshots/history.png)

---

## 📈 Analytics Dashboard

![Analytics](screenshots/analytics.png)

---

## 🤖 AI Medical Reports

![Reports](screenshots/reports.png)

---

## ⚙️ Settings

![Settings](screenshots/settings.png)

---

# 🎯 Future Enhancements

- 🔐 User Authentication
- 👨‍⚕️ Doctor Dashboard
- 📄 PDF Medical Report Export
- 📧 Email Report Sharing
- ☁️ Cloud Deployment
- 📱 Mobile Application
- 🦠 Multi-Disease Detection
- 🌐 Multi-language Support

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository

2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 👨‍💻 Author

**B. Varshith**

📧 Email: **vbvarshith@gmail.com**

🔗 GitHub: https://github.com/varshith525

🔗 LinkedIn: https://www.linkedin.com/in/varshith-bupana-04692825b/

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

---

# 📄 License

This project is licensed under the **MIT License**.
