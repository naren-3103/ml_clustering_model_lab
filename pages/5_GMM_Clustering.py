# This file implements the Gaussian Mixture Models (GMM) Clustering page for the Clustering Algorithm Lab.
# It allows users to perform GMM clustering on the generated dataset with adjustable number of components,
# visualize the clustered data, and display cluster probabilities for the first 10 points.

# Import necessary libraries: Streamlit for UI, scikit-learn for GaussianMixture, plotting utility
import streamlit as st
from sklearn.mixture import GaussianMixture
from utils.plotting import plot_clusters

# Set the page title
st.title("Gaussian Mixture Models")

# Check if a dataset has been generated; if not, warn the user and stop execution
if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()


# Retrieve the dataset from session state
df = st.session_state["dataset"]

# Slider in sidebar to select the number of components (clusters)
n_components = st.sidebar.slider(
    "Number of Components",
    2,
    10,
    4
)

# Display information about adjusting hyperparameters
st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)
# Button to run the clustering
run = st.sidebar.button("Run Clustering")

# If the run button is clicked
if run:
    # Perform GMM clustering with selected number of components
    model = GaussianMixture(
        n_components=n_components,
        random_state=42
    )

    # Fit the model to the data
    model.fit(df)

    # Predict cluster labels for each point
    labels = model.predict(df)

    # Get the probability of each point belonging to each cluster
    probabilities = model.predict_proba(df)

    # Plot the clustered data using the plotting utility
    fig = plot_clusters(
        df,
        labels,
        "Gaussian Mixture Clustering"
    )

    # Display the plot
    st.plotly_chart(fig, use_container_width=True)

    # Display subheader for cluster probabilities section
    st.subheader("Cluster Probabilities")

    # Display the probabilities for the first 10 points as a dataframe
    st.dataframe(probabilities[:10])

# Display explanatory text about how GMM works, its strengths, weaknesses, and use cases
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