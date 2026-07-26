import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Medical Intelligence Platform",
    page_icon="🩺",
    layout="wide"
)

# ---------------------------------------------------
# Custom CSS
# ---------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f5f9fc;
}

.big-title{
    font-size:42px;
    font-weight:bold;
    color:#1565C0;
}

.sub-title{
    font-size:20px;
    color:#555;
}

.result-card{
    background:#ffffff;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 0px 12px rgba(0,0,0,0.15);
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Load Model
# ---------------------------------------------------

@st.cache_resource
def load_model():
    return tf.keras.models.load_model("models/model.keras")

model = load_model()

IMG_SIZE = (224,224)

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

st.sidebar.title("🩺 Medical AI")

st.sidebar.markdown("---")

st.sidebar.write("### Model")

st.sidebar.success("EfficientNetB0")

st.sidebar.write("### Dataset")

st.sidebar.info("Chest X-Ray Pneumonia")

st.sidebar.write("### Features")

st.sidebar.write("""
✅ Pneumonia Detection

✅ Deep Learning

🚧 Grad-CAM (Coming Soon)

🚧 AI Report (Coming Soon)

🚧 Prediction History
""")

st.sidebar.markdown("---")

st.sidebar.caption("Advanced AI Medical Intelligence Platform")

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.markdown("<div class='big-title'>🩺 Advanced AI Medical Intelligence Platform</div>", unsafe_allow_html=True)

st.markdown("<div class='sub-title'>Upload a Chest X-ray Image to detect Pneumonia using Deep Learning.</div>", unsafe_allow_html=True)

st.write("")

# ---------------------------------------------------
# Upload
# ---------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Chest X-ray",
    type=["jpg","jpeg","png"]
)

if uploaded_file:

    col1,col2 = st.columns([1,1])

    image = Image.open(uploaded_file).convert("RGB")

    with col1:

        st.image(
            image,
            caption="Uploaded X-ray",
            use_container_width=True
        )

    img = image.resize(IMG_SIZE)

    img_array = np.array(img)

    img_array = np.expand_dims(img_array,axis=0)

    img_array = tf.keras.applications.efficientnet.preprocess_input(img_array)

    prediction = model.predict(img_array,verbose=0)[0][0]

    if prediction>=0.5:

        label="🦠 PNEUMONIA"

        confidence=float(prediction)

        color="red"

    else:

        label="✅ NORMAL"

        confidence=float(1-prediction)

        color="green"

    with col2:

        st.markdown("## Prediction Result")

        st.markdown(
            f"<div class='result-card'>"
            f"<h2 style='color:{color};'>{label}</h2>"
            f"</div>",
            unsafe_allow_html=True
        )

        st.write("")

        st.subheader("Confidence")

        st.progress(confidence)

        st.metric(
            label="Confidence Score",
            value=f"{confidence*100:.2f}%"
        )

        if confidence>0.90:

            st.success("High Confidence Prediction")

        elif confidence>0.70:

            st.warning("Moderate Confidence Prediction")

        else:

            st.error("Low Confidence Prediction")

        st.write("")

        st.subheader("Clinical Note")

        if label=="🦠 PNEUMONIA":

            st.info("""
This AI model predicts signs consistent with pneumonia.

This prediction should support—not replace—a clinical assessment by a qualified healthcare professional.
""")

        else:

            st.success("""
The uploaded X-ray appears consistent with a normal chest.

Clinical correlation is still recommended.
""")

st.markdown("---")

st.markdown(
"""
<div class='footer'>

Developed using ❤️ TensorFlow • Streamlit • EfficientNetB0

</div>
""",
unsafe_allow_html=True
)