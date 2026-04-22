# This file implements the Theory Explorer page for the Clustering Algorithm Lab.
# It allows users to select a clustering algorithm and view deeper theoretical explanations about how each algorithm works.

# Import Streamlit for UI
import streamlit as st

# Set the page title
st.title("Deep Theory Explorer")

# Selectbox to choose which algorithm's theory to explore
algorithm = st.selectbox(
    "Choose Algorithm",
    [
        "K-Means",
        "DBSCAN",
        "Hierarchical",
        "GMM"
    ]
)

# Display theory based on selected algorithm
if algorithm == "K-Means":
    # Display K-Means theory section
    st.markdown("""
    # K-Means Theory

    K-Means minimizes intra-cluster variance.

    Objective:

    Minimize distance between points and centroid.

    Weakness:
    fails on non-convex data.
    """)

elif algorithm == "DBSCAN":
    # Display DBSCAN theory section
    st.markdown("""
    # DBSCAN Theory

    Density-based clustering.

    Clusters form where point density is high.

    Excellent for anomaly detection.
    """)

elif algorithm == "Hierarchical":
    # Display Hierarchical theory section
    st.markdown("""
    # Hierarchical Theory

    Creates nested cluster structures.

    Dendrograms reveal hierarchy.
    """)

elif algorithm == "GMM":
    # Display GMM theory section
    st.markdown("""
    # GMM Theory

    Probabilistic clustering.

    Uses Gaussian distributions.

    Handles overlapping clusters.
    """)