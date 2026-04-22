import streamlit as st
from sklearn.mixture import GaussianMixture
from utils.plotting import plot_clusters

st.title("Gaussian Mixture Models")

if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()


df = st.session_state["dataset"]

n_components = st.sidebar.slider(
    "Number of Components",
    2,
    10,
    4
)

st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)
run = st.sidebar.button("Run Clustering")

if run:
    model = GaussianMixture(
        n_components=n_components,
        random_state=42
    )

    model.fit(df)

    labels = model.predict(df)

    probabilities = model.predict_proba(df)

    fig = plot_clusters(
        df,
        labels,
        "Gaussian Mixture Clustering"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Cluster Probabilities")

    st.dataframe(probabilities[:10])

st.markdown("""
## How GMM Works

GMM assumes data comes from multiple Gaussian distributions.

Unlike K-Means:
- points can belong partially to multiple clusters

Uses Expectation Maximization.

### Strengths
- Soft clustering
- Handles overlapping clusters
- Flexible cluster shapes

### Weaknesses
- Computationally expensive
- Sensitive to initialization

### Best Use Cases
- Recommendation systems
- Financial risk modeling
- Speaker recognition
""")