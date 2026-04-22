import streamlit as st
import pandas as pd

st.title("Algorithm Comparison")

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

st.dataframe(comparison)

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