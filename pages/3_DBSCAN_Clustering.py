import streamlit as st
from sklearn.cluster import DBSCAN
from utils.plotting import plot_clusters
from utils.metrics import calculate_metrics

if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()


df = st.session_state["dataset"]


eps = st.sidebar.slider(
    "Epsilon",
    0.1,
    3.0,
    0.5
)

min_samples = st.sidebar.slider(
    "Min Samples",
    2,
    20,
    5
)

st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)
run = st.button("Run Clustering")

if run:

    model = DBSCAN(
        eps=eps,
        min_samples=min_samples
    )

    labels = model.fit_predict(df)

    fig = plot_clusters(
        df,
        labels,
        "DBSCAN Clustering"
    )

    st.plotly_chart(fig, use_container_width=True)

    try:
        silhouette, db_index = calculate_metrics(df, labels)

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Silhouette Score", round(silhouette, 3))

        with col2:
            st.metric("Davies-Bouldin Index", round(db_index, 3))

    except:
        st.warning("Unable to calculate metrics")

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