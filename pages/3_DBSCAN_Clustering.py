# This file implements the DBSCAN Clustering page for the Clustering Algorithm Lab.
# It allows users to perform DBSCAN clustering on the generated dataset with adjustable epsilon and min_samples parameters,
# visualize the clustered data, and display evaluation metrics where possible.

# Import necessary libraries: Streamlit for UI, scikit-learn for DBSCAN, plotting and metrics utilities
import streamlit as st
from sklearn.cluster import DBSCAN
from utils.plotting import plot_clusters
from utils.metrics import calculate_metrics

# Check if a dataset has been generated; if not, warn the user and stop execution
if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()

# Retrieve the dataset from session state
df = st.session_state["dataset"]

# Slider in sidebar to select epsilon (maximum distance between points in a cluster)
eps = st.sidebar.slider(
    "Epsilon",
    0.1,
    3.0,
    0.5
)

# Slider to select minimum samples required to form a core point
min_samples = st.sidebar.slider(
    "Min Samples",
    2,
    20,
    5
)

# Display information about adjusting hyperparameters
st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)

# Button to run the clustering
run = st.button("Run Clustering")

# If the run button is clicked
if run:
    # Perform DBSCAN clustering with selected parameters
    model = DBSCAN(
        eps=eps,
        min_samples=min_samples
    )
    labels = model.fit_predict(df)

    # Plot the clustered data using the plotting utility
    fig = plot_clusters(
        df,
        labels,
        "DBSCAN Clustering"
    )
    st.plotly_chart(fig, use_container_width=True)

    # Try to calculate evaluation metrics; handle cases where it's not possible (e.g., all noise)
    try:
        silhouette, db_index = calculate_metrics(df, labels)

        # Display metrics in two columns
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Silhouette Score", round(silhouette, 3))
        with col2:
            st.metric("Davies-Bouldin Index", round(db_index, 3))
    except:
        st.warning("Unable to calculate metrics")

# Display explanatory text about how DBSCAN works, its strengths, weaknesses, and use cases
st.markdown("""
## How DBSCAN Works

DBSCAN groups points based on density.

### Key Concepts
- Core Points
- Border Points
- Noise Points

### Strengths
- Finds arbitrary shaped clusters
- Detects outliers naturally
- No need to specify cluster count

### Weaknesses
- Sensitive to epsilon selection
- Struggles with varying density clusters

### Best Use Cases
- Fraud detection
- Geospatial hotspot analysis
- Anomaly detection
""")