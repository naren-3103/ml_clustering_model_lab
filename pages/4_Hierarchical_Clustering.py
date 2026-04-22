# This file implements the Hierarchical Clustering page for the Clustering Algorithm Lab.
# It allows users to perform hierarchical clustering on the generated dataset with adjustable number of clusters and linkage method,
# visualize the clustered data and the dendrogram, and provide information about linkage methods.

# Import necessary libraries: Streamlit for UI, scikit-learn for AgglomerativeClustering, scipy for dendrogram and linkage, matplotlib for plotting, plotting utility
import streamlit as st
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt
from utils.plotting import plot_clusters

# Set the page title
st.title("Hierarchical Clustering")

# Check if a dataset has been generated; if not, warn the user and stop execution
if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()

# Retrieve the dataset from session state
df = st.session_state["dataset"]

# Slider in sidebar to select the number of clusters
n_clusters = st.sidebar.slider(
    "Number of Clusters",
    2,
    10,
    4
)

# Selectbox to choose the linkage method
linkage_type = st.sidebar.selectbox(
    "Linkage Method",
    ["ward", "complete", "average", "single"]
)

# Provide information about the selected linkage method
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
    
# Display information about adjusting hyperparameters
st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)

# Button to run the clustering
run = st.sidebar.button("Run Clustering")

# If the run button is clicked
if run:
    # Perform hierarchical clustering with selected parameters
    model = AgglomerativeClustering(
        n_clusters=n_clusters,
        linkage=linkage_type
    )
    labels = model.fit_predict(df)

    # Plot the clustered data using the plotting utility
    fig = plot_clusters(
        df,
        labels,
        "Hierarchical Clustering"
    )
    st.plotly_chart(fig, use_container_width=True)

    # Display subheader for dendrogram
    st.subheader("Dendrogram")

    # Compute the linkage matrix for the dendrogram
    linked = linkage(df, method=linkage_type)

    # Create and display the dendrogram plot
    fig2, ax = plt.subplots(figsize=(10, 5))
    dendrogram(linked)
    st.pyplot(fig2)

# Display explanatory text about how hierarchical clustering works, its strengths, weaknesses, and use cases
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