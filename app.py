# This file is the main entry point for the Clustering Algorithm Lab Streamlit application.
# It sets up the page configuration, displays the welcome screen, and provides navigation to different clustering algorithm pages.

# Import the Streamlit library for building the web app
import streamlit as st

# Configure the page settings: title and wide layout for better visualization
st.set_page_config(
    page_title="Clustering Algorithm Lab",
    layout="wide"
)

# Set the main title of the application
st.title("Clustering Algorithm Visual Learning Lab")

# Display a welcome message explaining the purpose of the app
st.markdown("""
Welcome to the Clustering Algorithm Lab.

This application helps you understand clustering algorithms visually and practically.

You will explore:
- K-Means
- DBSCAN
- Hierarchical Clustering
- Gaussian Mixture Models

Use the sidebar to navigate.
""")

# Display an image related to clustering (from a URL)
st.image("https://miro.medium.com/max/1400/1*rw8IUza1dbffBhiA4i0GNQ.png")