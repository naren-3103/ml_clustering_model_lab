# This utility file contains functions for calculating clustering evaluation metrics.
# It provides Silhouette Score and Davies-Bouldin Index calculations to assess clustering quality.

# Import sklearn metrics functions
from sklearn.metrics import silhouette_score
from sklearn.metrics import davies_bouldin_score

# Function to calculate clustering metrics
def calculate_metrics(X, labels):
    # Get the set of unique labels to check if clustering was successful
    unique_labels = set(labels)

    # If there's only one cluster or all points are noise, return None (metrics not meaningful)
    if len(unique_labels) <= 1:
        return None, None

    # Calculate Silhouette Score: measures how similar an object is to its own cluster vs other clusters
    silhouette = silhouette_score(X, labels)

    # Calculate Davies-Bouldin Index: measures the average similarity between each cluster and its most similar cluster
    db_index = davies_bouldin_score(X, labels)

    # Return the calculated metrics
    return silhouette, db_index