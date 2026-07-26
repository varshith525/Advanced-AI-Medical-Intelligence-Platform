from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from PIL import Image
import tensorflow as tf
import numpy as np
import cv2
import sqlite3
import os

from backend.gemini import generate_medical_report
from gradcam import generate_gradcam, overlay_heatmap

# ==========================================================
# FastAPI App
# ==========================================================

app = FastAPI(
    title="Advanced AI Medical Intelligence Platform",
    description="Chest X-Ray Disease Detection using EfficientNetB0 + Grad-CAM + Gemini AI",
    version="1.0.0"
)

# ==========================================================
# CORS
# ==========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================================
# Create Required Folders
# ==========================================================

os.makedirs("database", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# ==========================================================
# Static Files
# ==========================================================

app.mount(
    "/outputs",
    StaticFiles(directory="outputs"),
    name="outputs"
)

# ==========================================================
# Load AI Model
# ==========================================================

MODEL_PATH = "models/model.keras"

model = tf.keras.models.load_model(MODEL_PATH)

IMG_SIZE = 224

# ==========================================================
# Database
# ==========================================================

DB_PATH = "database/history.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def save_prediction(
    filename,
    prediction,
    confidence,
    gradcam_path,
    ai_report
):
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO predictions
        (
            filename,
            prediction,
            confidence,
            gradcam_path,
            ai_report
        )
        VALUES
        (?, ?, ?, ?, ?)
        """,
        (
            filename,
            prediction,
            confidence,
            gradcam_path,
            ai_report
        )
    )

    conn.commit()
    conn.close()


# ==========================================================
# Home API
# ==========================================================

@app.get("/")
def home():

    return {
        "status": "Running",
        "application": "Advanced AI Medical Intelligence Platform",
        "model": "EfficientNetB0",
        "database": "SQLite",
        "ai": "Gemini"
    }

# ==========================================================
# Predict API
# ==========================================================

@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    # Read uploaded image
    image = Image.open(file.file).convert("RGB")
    image = image.resize((IMG_SIZE, IMG_SIZE))

    image_array = np.array(image)
    img = image_array / 255.0
    img = np.expand_dims(img, axis=0)

    # ---------------- Prediction ----------------

    prediction = model.predict(img, verbose=0)[0][0]

    if prediction > 0.5:
        disease = "PNEUMONIA"
        confidence = float(prediction * 100)
    else:
        disease = "NORMAL"
        confidence = float((1 - prediction) * 100)

    confidence = round(confidence, 2)

    # ---------------- Grad-CAM ----------------

    heatmap = generate_gradcam(model, img)

    overlay = overlay_heatmap(
        image_array,
        heatmap
    )

    gradcam_filename = "gradcam.png"
    gradcam_path = os.path.join(
        "outputs",
        gradcam_filename
    )

    cv2.imwrite(
        gradcam_path,
        cv2.cvtColor(
            overlay,
            cv2.COLOR_RGB2BGR
        )
    )

    gradcam_url = (
        "http://127.0.0.1:8000/outputs/"
        + gradcam_filename
    )

    # ---------------- Gemini AI Report ----------------

    ai_report = generate_medical_report(
        disease,
        confidence
    )

    # ---------------- Save to Database ----------------

    save_prediction(
        filename=file.filename,
        prediction=disease,
        confidence=confidence,
        gradcam_path=gradcam_url,
        ai_report=ai_report
    )

    # ---------------- Response ----------------

    return {
        "filename": file.filename,
        "prediction": disease,
        "confidence": confidence,
        "gradcam": gradcam_url,
        "report": ai_report
    }

# ==========================================================
# Get All Reports
# ==========================================================

@app.get("/reports")
def get_reports():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM predictions
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    reports = []

    for row in rows:

        reports.append({

            "id": row["id"],
            "filename": row["filename"],
            "prediction": row["prediction"],
            "confidence": row["confidence"],
            "gradcam_path": row["gradcam_path"],
            "ai_report": row["ai_report"],
            "created_at": row["created_at"]

        })

    return reports


# ==========================================================
# Get Single Report
# ==========================================================

@app.get("/report/{report_id}")
def get_report(report_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM predictions
        WHERE id=?
    """, (report_id,))

    row = cursor.fetchone()

    conn.close()

    if row is None:

        return {
            "error": "Report not found"
        }

    return {

        "id": row["id"],
        "filename": row["filename"],
        "prediction": row["prediction"],
        "confidence": row["confidence"],
        "gradcam_path": row["gradcam_path"],
        "ai_report": row["ai_report"],
        "created_at": row["created_at"]

    }

# ==========================================================
# Delete Report
# ==========================================================

@app.delete("/reports/{report_id}")
def delete_report(report_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM predictions
        WHERE id=?
        """,
        (report_id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    if deleted == 0:
        return {
            "error": "Report not found"
        }

    return {
        "message": "Report deleted successfully"
    }

# ==========================================================
# History API
# ==========================================================

@app.get("/history")
def history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            filename,
            prediction,
            confidence,
            created_at
        FROM predictions
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    history = []

    for row in rows:

        history.append({

            "id": row["id"],
            "filename": row["filename"],
            "prediction": row["prediction"],
            "confidence": row["confidence"],
            "created_at": row["created_at"]

        })

    return history

# ==========================================================
# Analytics API
# ==========================================================

@app.get("/analytics")
def analytics():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM predictions"
    )

    total = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM predictions
        WHERE prediction='NORMAL'
        """
    )

    normal = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM predictions
        WHERE prediction='PNEUMONIA'
        """
    )

    pneumonia = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT AVG(confidence)
        FROM predictions
        """
    )

    avg = cursor.fetchone()[0]

    conn.close()

    return {

        "total_scans": total,

        "normal_cases": normal,

        "pneumonia_cases": pneumonia,

        "average_confidence":
            round(avg if avg else 0, 2)

    }
