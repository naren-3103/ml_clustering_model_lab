from sklearn.metrics import silhouette_score
from sklearn.metrics import davies_bouldin_score


def calculate_metrics(X, labels):

    unique_labels = set(labels)

    if len(unique_labels) <= 1:
        return None, None

    silhouette = silhouette_score(X, labels)
    db_index = davies_bouldin_score(X, labels)

    return silhouette, db_index