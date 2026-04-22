# Clustering Algorithm Lab

An interactive Streamlit application for learning and comparing clustering algorithms visually.

## Overview

This application provides a hands-on learning experience with four major clustering algorithms:
- **K-Means Clustering**: Centroid-based algorithm that partitions data into K clusters
- **DBSCAN (Density-Based Spatial Clustering of Applications with Noise)**: Density-based algorithm that finds arbitrary-shaped clusters and identifies outliers
- **Hierarchical Clustering**: Builds a hierarchy of clusters using agglomerative or divisive approaches
- **Gaussian Mixture Models (GMM)**: Probabilistic model that assumes data comes from a mixture of Gaussian distributions

## Features

- **Interactive Dataset Generation**: Create synthetic datasets (blobs, moons, circles) with adjustable parameters
- **Visual Clustering**: See how each algorithm performs on different data shapes
- **Parameter Tuning**: Adjust hyperparameters and observe their effects in real-time
- **Evaluation Metrics**: View Silhouette Score and Davies-Bouldin Index for clustering quality assessment
- **Algorithm Comparison**: Side-by-side comparison of algorithm characteristics and use cases
- **Theory Explorer**: Deep dive into the mathematical foundations of each algorithm

## Clustering Algorithms Overview

### K-Means Clustering
- **Type**: Centroid-based, hard clustering
- **Pros**: Fast, scalable, easy to interpret
- **Cons**: Assumes spherical clusters, sensitive to outliers, requires specifying K
- **Best for**: Clean data with spherical clusters, large datasets

### DBSCAN
- **Type**: Density-based
- **Pros**: Finds arbitrary-shaped clusters, handles noise/outliers, no need to specify cluster count
- **Cons**: Sensitive to parameter selection, struggles with varying densities
- **Best for**: Irregular cluster shapes, outlier detection, geospatial data

### Hierarchical Clustering
- **Type**: Agglomerative/divisive
- **Pros**: No need to specify K beforehand, provides hierarchical structure, interpretable dendrograms
- **Cons**: Computationally expensive, poor scalability
- **Best for**: Small to medium datasets, when hierarchy matters

### Gaussian Mixture Models (GMM)
- **Type**: Probabilistic, soft clustering
- **Pros**: Handles overlapping clusters, provides cluster probabilities, flexible cluster shapes
- **Cons**: Computationally expensive, sensitive to initialization
- **Best for**: Overlapping clusters, probabilistic membership needed

## Pipeline and Usage

### Step-by-Step Guide

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   streamlit run app.py
   ```

3. **Generate Dataset** (Page 1)
   - Select dataset type: Blobs (spherical), Moons (crescent), or Circles (concentric)
   - Adjust number of samples and noise level
   - Click "Generate Data" to create your dataset

4. **Explore Clustering Algorithms** (Pages 2-5)
   - Navigate to individual algorithm pages
   - Adjust hyperparameters (K for K-Means, eps/min_samples for DBSCAN, etc.)
   - Click "Run Clustering" to see results
   - View visualizations and evaluation metrics

5. **Compare Algorithms** (Page 6)
   - Review the comparison table
   - Understand when to use each algorithm

6. **Deepen Understanding** (Page 7)
   - Explore theoretical foundations
   - Learn about mathematical principles

### Data Flow
1. Dataset generation → Session storage
2. Algorithm selection → Parameter tuning → Clustering execution
3. Results visualization → Metrics calculation → Display

### Key Concepts Covered
- Unsupervised learning
- Cluster validation metrics
- Hyperparameter sensitivity
- Algorithm selection criteria
- Visual learning of clustering behavior

## Requirements

- Python 3.7+
- Streamlit
- scikit-learn
- pandas
- numpy
- matplotlib
- plotly
- scipy

## Project Structure

```
clustering_lab/
├── app.py                 # Main Streamlit application
├── pages/                 # Individual algorithm pages
│   ├── 1_Data_Generator.py
│   ├── 2_KMeans_Clustering.py
│   ├── 3_DBSCAN_Clustering.py
│   ├── 4_Hierarchical_Clustering.py
│   ├── 5_GMM_Clustering.py
│   ├── 6_Algorithm_Comparison.py
│   └── 7_Theory_Explorer.py
├── utils/                 # Utility functions
│   ├── data_generator.py  # Dataset creation
│   ├── plotting.py        # Visualization functions
│   ├── metrics.py         # Evaluation metrics
│   └── explanations.py    # Algorithm explanations
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Learning Outcomes

After using this application, you will understand:
- How different clustering algorithms work
- When to choose each algorithm
- The impact of hyperparameters on results
- How to evaluate clustering quality
- The relationship between data shape and algorithm performance