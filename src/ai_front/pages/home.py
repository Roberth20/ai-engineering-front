import streamlit as st

st.set_page_config(
    page_title="AI Engineering Projects",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Welcome to my playground!")

st.sidebar.success("Choose a project.")

st.markdown(
    """
This is a personal and public playground to use with a confortable interface
my current semi-productive projects of **AI engineering.**.

I'm a data scientist which is going deeper with Machine Learning and AI systems for production. This project aims to build those skills by:

* Build front-end and back-end services to interact with LLM and their ecosystem.
* Face problems by **myself** of productive environment using docker, networkds and data systems
* Polish my AI/ML deployment related data scientist skills with personal practice.
* Learn new things and challenge me.

With those words, this is the main visual interface to interact with all the systems I'm building, so it's going to grow in an interesting way.

### Projects
You can check the current finished projects in the sidebar. They are listed but the network must be up to work (The containers of each one).

I would recommend to try all of them by yourself to clone the repositories and build the containers (TODO: Add a more detailed explanation)
"""
)
