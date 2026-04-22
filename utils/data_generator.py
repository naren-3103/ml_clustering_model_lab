# This utility file contains functions for generating synthetic datasets for clustering demonstrations.
# It provides different types of datasets (Blobs, Moons, Circles) with adjustable parameters like number of samples and noise.

# Import sklearn dataset generation functions and pandas for data manipulation
from sklearn.datasets import make_blobs
from sklearn.datasets import make_moons
from sklearn.datasets import make_circles
import pandas as pd

# Function to generate a dataset based on the specified type and parameters
def generate_dataset(dataset_type, n_samples, noise):
    # Generate blobs dataset: spherical clusters
    if dataset_type == "Blobs":
        X, y = make_blobs(
            n_samples=n_samples,
            centers=4,
            cluster_std=1.2,
            random_state=42
        )

    # Generate moons dataset: crescent-shaped clusters
    elif dataset_type == "Moons":
        X, y = make_moons(
            n_samples=n_samples,
            noise=noise,
            random_state=42
        )

    # Generate circles dataset: concentric circles
    elif dataset_type == "Circles":
        X, y = make_circles(
            n_samples=n_samples,
            noise=noise,
            factor=0.5,
            random_state=42
        )

    # Convert the feature array to a pandas DataFrame with column names
    df = pd.DataFrame(X, columns=["Feature 1", "Feature 2"])

    # Return the DataFrame and the true labels (for reference, though not used in unsupervised clustering)
    return df, y

