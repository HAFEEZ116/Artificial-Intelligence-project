"""Main app. Chalane ke liye: streamlit run app.py"""

import json
from pathlib import Path

import streamlit as st
from PIL import Image

from backend.prediction import mri_classification
from ui import components
from ui.styles import CSS

BACKEND = Path(__file__).resolve().parent / "backend"
MODEL_PATH = BACKEND / "mri_classifier.h5"
METRICS_PATH = BACKEND / "model_metrics.json"


def load_metrics():
    if not METRICS_PATH.is_file():
        return None
    return json.loads(METRICS_PATH.read_text(encoding="utf-8"))


def predict(image):
    """Model chalata hai. Masla ho to error dikha kar None deta hai."""
    if not MODEL_PATH.is_file() or MODEL_PATH.stat().st_size < 1000:
        st.error("The trained model is missing or incomplete. Restore backend/mri_classifier.h5.")
        return None
    try:
        with st.spinner("Checking the scan..."):
            return mri_classification(image, str(MODEL_PATH))
    except Exception as exc:
        st.error(f"The model could not process this image: {exc}")
        return None


st.set_page_config(page_title="Brain Tumor MRI Classifier", page_icon="🧠", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)
components.header()
components.sidebar(load_metrics())

scan_column, result_column = st.columns(2, gap="large")

with scan_column:
    uploaded_file = st.file_uploader("Choose an MRI image", type=["jpg", "png", "jpeg"])
    check_mri = st.button("Check MRI", type="primary")
    image = Image.open(uploaded_file) if uploaded_file else None
    if image:
        st.image(image, caption="Uploaded MRI", use_container_width=True)

with result_column:
    output = None
    if check_mri and image is None:
        st.warning("Upload an MRI image before selecting Check MRI.")
    elif check_mri:
        output = predict(image)

    if output:
        components.result(*output)
    else:
        components.empty_result()

st.divider()
st.caption(
    "For research and demonstration only. This model is not a medical device "
    "and cannot diagnose a brain tumor. Consult a qualified clinician."
)
