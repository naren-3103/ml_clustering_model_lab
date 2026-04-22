import streamlit as st
from utils.data_generator import generate_dataset
import plotly.express as px

st.title("Dataset Generator")

st.sidebar.header("Dataset Controls")


dataset_type = st.sidebar.selectbox(
    "Select Dataset",
    ["Blobs", "Moons", "Circles"]
)

n_samples = st.sidebar.slider(
    "Number of Samples",
    100,
    2000,
    500
)

noise = st.sidebar.slider(
    "Noise",
    0.0,
    0.5,
    0.1
)

st.sidebar.info(
    "Adjust dataset parameters and click Generate Data"
)

generate = st.sidebar.button("Generate Data")

if generate:

    df, y = generate_dataset(
        dataset_type,
        n_samples,
        noise
    )

    st.session_state["dataset"] = df
    
    st.success("Dataset generated and stored in session state")

    if "dataset" in st.session_state:

        df = st.session_state["dataset"]

        fig = px.scatter(
            df,
            x="Feature 1",
            y="Feature 2",
            title=f"{dataset_type} Dataset"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

st.markdown("""
### Why this matters

Different clustering algorithms behave differently depending on data shape.

- Blobs → ideal for K-Means
- Moons → good for DBSCAN
- Circles → challenging for centroid-based methods
""")