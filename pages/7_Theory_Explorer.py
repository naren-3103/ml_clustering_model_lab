import streamlit as st

st.title("Deep Theory Explorer")

algorithm = st.selectbox(
    "Choose Algorithm",
    [
        "K-Means",
        "DBSCAN",
        "Hierarchical",
        "GMM"
    ]
)

if algorithm == "K-Means":

    st.markdown("""
    # K-Means Theory

    K-Means minimizes intra-cluster variance.

    Objective:

    Minimize distance between points and centroid.

    Weakness:
    fails on non-convex data.
    """)

elif algorithm == "DBSCAN":

    st.markdown("""
    # DBSCAN Theory

    Density-based clustering.

    Clusters form where point density is high.

    Excellent for anomaly detection.
    """)

elif algorithm == "Hierarchical":

    st.markdown("""
    # Hierarchical Theory

    Creates nested cluster structures.

    Dendrograms reveal hierarchy.
    """)

elif algorithm == "GMM":

    st.markdown("""
    # GMM Theory

    Probabilistic clustering.

    Uses Gaussian distributions.

    Handles overlapping clusters.
    """)