import io
import mimetypes
import os

import requests
import streamlit as st
from PIL import Image

from ai_front import load_env

load_env()

mimetypes.init()
FASTAPI_URL = os.environ["BACKEND_URL"]

# Title and description in main area
st.title("Latex OCR with LLMs")

# Add clear button to top right
col1, col2 = st.columns([6, 1])
with col2:
    if st.button("Clear 🗑️"):
        if "ocr_result" in st.session_state:
            del st.session_state["ocr_result"]
        st.rerun()

st.markdown(
    '<p style="margin-top: -20px;">Extract LaTeX code from images using Llama!</p>',
    unsafe_allow_html=True,
)

st.markdown("---")

# Move upload controls to sidebar
with st.sidebar:
    st.header("Upload Image")
    uploaded_file = st.file_uploader("Choose an image...", type=["png", "jpg", "jpeg"])

    if uploaded_file is not None:
        # Display the uploaded image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image")

        if st.button("Extract LaTeX 🔍", type="primary"):
            buffer = io.BytesIO()
            image.save(buffer, format=image.format)
            mmtype = mimetypes.guess_file_type("image." + image.format.lower())[0]
            with st.spinner("Processing image..."):
                try:
                    response = requests.post(
                        url=FASTAPI_URL + "/latex-ocr",
                        files={"file": ("user-image", buffer.getvalue(), mmtype)},
                    )
                    if response.status_code == 200:
                        st.session_state["ocr_result"] = response.json()["code"]
                    else:
                        st.error(f"Error {response.json()}")
                except Exception as e:
                    st.error(f"Error processing image: {str(e)}")


# Main content area for results
if "ocr_result" in st.session_state:
    st.markdown("### LaTeX Code")
    st.code(st.session_state["ocr_result"], language="latex")

    st.markdown("### LaTeX Rendered")

    cleaned_latex = st.session_state["ocr_result"].replace(r"\[", "").replace(r"\]", "")
    st.latex(cleaned_latex)

else:
    st.info("Upload an image and click 'Extract LaTeX' to see the results here.")

# Footer
st.markdown("---")
