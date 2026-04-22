# This file implements the K-Means Clustering page for the Clustering Algorithm Lab.
# It allows users to perform K-Means clustering on the generated dataset, visualize the elbow method for choosing K,
# display the clustered data, and show evaluation metrics like Silhouette Score and Davies-Bouldin Index.

# Import necessary libraries: Streamlit for UI, scikit-learn for K-Means, plotting and metrics utilities, matplotlib for elbow plot
import streamlit as st
from sklearn.cluster import KMeans
from utils.plotting import plot_clusters
from utils.metrics import calculate_metrics
import matplotlib.pyplot as plt

# Set the page title
st.title("K-Means Clustering")

# Check if a dataset has been generated; if not, warn the user and stop execution
if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()

# Retrieve the dataset from session state
df = st.session_state["dataset"]

# Slider in sidebar to select the number of clusters (K)
k = st.sidebar.slider(
    "Number of Clusters (K)",
    2,
    10,
    4
)

# Display information about adjusting hyperparameters
st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)

# Button to run the clustering
run = st.button("Run Clustering")

# If the run button is clicked
if run: 
    # Initialize list to store Within-Cluster Sum of Squares (WCSS) for elbow method
    wcss = []

    # Range of K values to test for elbow method
    K_range = range(1, 11)

    # For each K, fit K-Means and calculate WCSS
    for i in K_range:
        km = KMeans(
            n_clusters=i,
            random_state=42
        )
        km.fit(df)
        wcss.append(km.inertia_)
    
    # Create a plot for the elbow method
    fig_elbow, ax = plt.subplots()
    ax.plot(K_range, wcss, marker='o')
    ax.set_title("Elbow Method")
    ax.set_xlabel("Number of Clusters")
    ax.set_ylabel("WCSS")
    st.pyplot(fig_elbow)   
    
    # Perform K-Means clustering with the selected K
    model = KMeans(
        n_clusters=k,
        random_state=42
    )
    labels = model.fit_predict(df)

    # Plot the clustered data using the plotting utility
    fig = plot_clusters(
        df,
        labels,
        "K-Means Clustering"
    )
    st.plotly_chart(fig, use_container_width=True)

    # Calculate evaluation metrics
    silhouette, db_index = calculate_metrics(df, labels)

    # Display metrics in two columns
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Silhouette Score", round(silhouette, 3))
    with col2:
        st.metric("Davies-Bouldin Index", round(db_index, 3))

# Display explanatory text about how K-Means works, its strengths, weaknesses, and use cases
st.markdown("""
    ## How K-Means Works

    1. Randomly initialize centroids
    2. Assign points to nearest centroid
    3. Recalculate centroid positions
    4. Repeat until convergence

    ### Strengths
    - Fast
    - Scalable
    - Easy to interpret

    ### Weaknesses
    - Assumes spherical clusters
    - Sensitive to outliers
    - Must choose K beforehand

    ### Best Use Cases
    - Customer segmentation
    - Market analysis
    - Behavioral grouping
    """)