// ======================================
// MediAI Pro - AI Scan
// ======================================

const API_URL = "http://127.0.0.1:8000/predict";

// Elements
const imageInput = document.getElementById("imageInput");
const predictBtn = document.getElementById("predictBtn");
const previewImage = document.getElementById("previewImage");

const prediction = document.getElementById("prediction");
const confidence = document.getElementById("confidence");
const gradcamImage = document.getElementById("gradcamImage");
const reportText = document.getElementById("reportText");

console.log("Scan page loaded");

// -----------------------------
// Image Preview
// -----------------------------
imageInput.addEventListener("change", () => {

    const file = imageInput.files[0];

    if (!file) return;

    previewImage.src = URL.createObjectURL(file);

});

// -----------------------------
// Analyze Button
// -----------------------------
predictBtn.addEventListener("click", async () => {

    const file = imageInput.files[0];

    if (!file) {
        alert("Please choose an X-Ray image.");
        return;
    }

    // Loading state
    prediction.textContent = "Analyzing...";
    confidence.textContent = "--";
    reportText.textContent = "Generating medical report...";

    predictBtn.disabled = true;
    predictBtn.textContent = "Analyzing...";

    const formData = new FormData();
    formData.append("file", file);

    try {

        const response = await fetch(API_URL, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("Prediction failed");
        }

        const data = await response.json();

        console.log("Prediction Result:", data);

        // Prediction
        prediction.textContent = data.prediction;

        // Confidence
        confidence.textContent = data.confidence + "%";

        // Grad-CAM
        if (data.gradcam) {
            gradcamImage.src = data.gradcam + "?t=" + Date.now();
        }

        // Report
        if (data.report) {
            reportText.innerHTML = data.report.replace(/\n/g, "<br>");
        } else {
            reportText.textContent = "No report available.";
        }

    } catch (error) {

        console.error(error);

        prediction.textContent = "Error";
        confidence.textContent = "--";
        reportText.textContent = "Unable to connect to the backend.";

    } finally {

        predictBtn.disabled = false;
        predictBtn.textContent = "Analyze X-Ray";

    }

});