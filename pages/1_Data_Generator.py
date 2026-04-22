# This file implements the Data Generator page for the Clustering Algorithm Lab.
# It allows users to select and generate different types of synthetic datasets (Blobs, Moons, Circles) with adjustable parameters like number of samples and noise.
# The generated dataset is stored in the session state for use by other clustering pages.

# Import necessary libraries: Streamlit for UI, data generator utility, and Plotly for visualization
import streamlit as st
from utils.data_generator import generate_dataset
import plotly.express as px

# Set the page title
st.title("Dataset Generator")

# Create a sidebar header for dataset controls
st.sidebar.header("Dataset Controls")

# Allow user to select the type of dataset
dataset_type = st.sidebar.selectbox(
    "Select Dataset",
    ["Blobs", "Moons", "Circles"]
)

# Slider to adjust the number of samples in the dataset
n_samples = st.sidebar.slider(
    "Number of Samples",
    100,
    2000,
    500
)

# Slider to adjust the noise level in the dataset
noise = st.sidebar.slider(
    "Noise",
    0.0,
    0.5,
    0.1
)

# Display information about adjusting parameters
st.sidebar.info(
    "Adjust dataset parameters and click Generate Data"
)

# Button to generate the dataset
generate = st.sidebar.button("Generate Data")

# If the generate button is clicked
if generate:
    # Generate the dataset using the utility function
    df, y = generate_dataset(
        dataset_type,
        n_samples,
        noise
    )

    # Store the generated dataset in session state for other pages to access
    st.session_state["dataset"] = df
    
    # Display success message
    st.success("Dataset generated and stored in session state")

# If a dataset exists in session state
if "dataset" in st.session_state:
    # Retrieve the dataset
    df = st.session_state["dataset"]

    # Create a scatter plot of the dataset
    fig = px.scatter(
        df,
        x="Feature 1",
        y="Feature 2",
        title=f"{dataset_type} Dataset"
    )

    # Display the plot
    st.plotly_chart(
        fig,
        use_container_width=True
    )

# Display explanatory text about why different datasets matter for clustering
st.markdown("""
### Why this matters

Different clustering algorithms behave differently depending on data shape.

- Blobs → ideal for K-Means
- Moons → good for DBSCAN
- Circles → challenging for centroid-based methods
""")