# This file implements the Algorithm Comparison page for the Clustering Algorithm Lab.
# It displays a comparison table of the four clustering algorithms (K-Means, DBSCAN, Hierarchical, GMM) 
# with their characteristics and provides practical guidance on when to use each algorithm.

# Import necessary libraries: Streamlit for UI, pandas for data manipulation
import streamlit as st
import pandas as pd

# Set the page title
st.title("Algorithm Comparison")

# Create a comparison dataframe with algorithm characteristics
comparison = pd.DataFrame({
    "Algorithm": [
        "K-Means",
        "DBSCAN",
        "Hierarchical",
        "GMM"
    ],
    "Needs Cluster Count": [
        "Yes",
        "No",
        "No",
        "Yes"
    ],
    "Handles Noise": [
        "No",
        "Yes",
        "Limited",
        "Limited"
    ],
    "Cluster Shape Flexibility": [
        "Low",
        "High",
        "Medium",
        "High"
    ],
    "Scalability": [
        "High",
        "Medium",
        "Low",
        "Medium"
    ]
})

# Display the comparison dataframe
st.dataframe(comparison)

# Display practical understanding section with guidance on when to use each algorithm
st.markdown("""
## Practical Understanding

### Use K-Means when:
- data is clean
- clusters are spherical
- scalability matters

### Use DBSCAN when:
- outlier detection matters
- cluster shapes are irregular

### Use Hierarchical when:
- hierarchy matters
- interpretability matters

### Use GMM when:
- overlap exists between clusters
- probabilistic membership matters
""")