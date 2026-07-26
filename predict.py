import sys
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image

# ==========================================
# Configuration
# ==========================================

MODEL_PATH = "models/model.keras"

IMG_SIZE = (224, 224)

CLASS_NAMES = [
    "NORMAL",
    "PNEUMONIA"
]

# ==========================================
# Load Model
# ==========================================

print("Loading model...")

model = tf.keras.models.load_model(MODEL_PATH)

print("Model loaded successfully.\n")

# ==========================================
# Get Image Path
# ==========================================

if len(sys.argv) != 2:
    print("Usage:")
    print("python predict.py image_path")
    sys.exit()

image_path = sys.argv[1]

# ==========================================
# Load Image
# ==========================================

img = image.load_img(
    image_path,
    target_size=IMG_SIZE
)

img_array = image.img_to_array(img)

img_array = np.expand_dims(img_array, axis=0)

img_array = tf.keras.applications.efficientnet.preprocess_input(img_array)

# ==========================================
# Predict
# ==========================================

prediction = model.predict(img_array, verbose=0)[0][0]

if prediction >= 0.5:
    predicted_class = CLASS_NAMES[1]
    confidence = prediction
else:
    predicted_class = CLASS_NAMES[0]
    confidence = 1 - prediction

print("======================================")
print("Prediction :", predicted_class)
print(f"Confidence : {confidence*100:.2f}%")
print("======================================")