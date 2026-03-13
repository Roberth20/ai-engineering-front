import streamlit as st

home = st.Page("pages/home.py", title="AI Engineering Projects", icon="🤖")
latex_ocr = st.Page("pages/ocr/latex.py", title="Latex with LLMs", icon="🦙")
general_ocr = st.Page("pages/ocr/general.py", title="Text from Image", icon="✍️")

pg = st.navigation({"Main": [home], "OCR": [latex_ocr, general_ocr]})


st.set_page_config(
    page_title="AI Engineering Projects",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

pg.run()
