from sklearn.datasets import make_blobs
from sklearn.datasets import make_moons
from sklearn.datasets import make_circles
import pandas as pd

def generate_dataset(dataset_type, n_samples, noise):

    if dataset_type == "Blobs":
        X, y = make_blobs(
            n_samples=n_samples,
            centers=4,
            cluster_std=1.2,
            random_state=42
        )

    elif dataset_type == "Moons":
        X, y = make_moons(
            n_samples=n_samples,
            noise=noise,
            random_state=42
        )

    elif dataset_type == "Circles":
        X, y = make_circles(
            n_samples=n_samples,
            noise=noise,
            factor=0.5,
            random_state=42
        )

    df = pd.DataFrame(X, columns=["Feature 1", "Feature 2"])

    return df, y

