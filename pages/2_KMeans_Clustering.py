import streamlit as st
from sklearn.cluster import KMeans
from utils.plotting import plot_clusters
from utils.metrics import calculate_metrics
import matplotlib.pyplot as plt

st.title("K-Means Clustering")

if "dataset" not in st.session_state:
    st.warning("Generate dataset first")
    st.stop()


df = st.session_state["dataset"]

k = st.sidebar.slider(
    "Number of Clusters (K)",
    2,
    10,
    4
)

st.sidebar.info(
    "Adjust hyperparameters and click Run Clustering"
)
run = st.button("Run Clustering")

if run: 
    wcss = []

    K_range = range(1, 11)

    for i in K_range:

        km = KMeans(
            n_clusters=i,
            random_state=42
        )

        km.fit(df)

        wcss.append(km.inertia_)
    
    fig_elbow, ax = plt.subplots()

    ax.plot(K_range, wcss, marker='o')

    ax.set_title("Elbow Method")

    ax.set_xlabel("Number of Clusters")

    ax.set_ylabel("WCSS")

    st.pyplot(fig_elbow)   
    
    
    model = KMeans(
        n_clusters=k,
        random_state=42
    )

    labels = model.fit_predict(df)

    fig = plot_clusters(
        df,
        labels,
        "K-Means Clustering"
    )

    st.plotly_chart(fig, use_container_width=True)

    silhouette, db_index = calculate_metrics(df, labels)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Silhouette Score", round(silhouette, 3))

    with col2:
        st.metric("Davies-Bouldin Index", round(db_index, 3))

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