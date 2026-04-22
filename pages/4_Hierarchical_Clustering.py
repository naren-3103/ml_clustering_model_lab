import streamlit as st
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt
from utils.plotting import plot_clusters


st.title("Hierarchical Clustering")

if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()


df = st.session_state["dataset"]

n_clusters = st.sidebar.slider(
    "Number of Clusters",
    2,
    10,
    4
)

linkage_type = st.sidebar.selectbox(
    "Linkage Method",
    ["ward", "complete", "average", "single"]
)

if linkage_type == "ward":

    st.sidebar.success(
        "Ward minimizes cluster variance. "
        "Best for compact spherical clusters."
    )

elif linkage_type == "complete":

    st.sidebar.success(
        "Complete linkage uses maximum distance "
        "between points. Produces compact clusters."
    )

elif linkage_type == "average":

    st.sidebar.success(
        "Average linkage uses average pairwise "
        "distance between clusters."
    )

elif linkage_type == "single":

    st.sidebar.warning(
        "Single linkage uses minimum distance. "
        "Can create chain-like clusters."
    )
    
st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)
run = st.sidebar.button("Run Clustering")

if run:
    model = AgglomerativeClustering(
        n_clusters=n_clusters,
        linkage=linkage_type
    )

    labels = model.fit_predict(df)

    fig = plot_clusters(
        df,
        labels,
        "Hierarchical Clustering"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Dendrogram")
    linked = linkage(df, method=linkage_type)

    fig2, ax = plt.subplots(figsize=(10, 5))

    dendrogram(linked)

    st.pyplot(fig2)

st.markdown("""
## How Hierarchical Clustering Works

Starts with every point as its own cluster.

Repeatedly merges closest clusters.

Produces a dendrogram tree structure.

### Strengths
- No need to define K initially
- Hierarchical interpretation
- Useful for taxonomy creation

### Weaknesses
- Computationally expensive
- Poor scalability

### Best Use Cases
- Biological taxonomy
- Document hierarchy
- Customer hierarchy analysis
""")