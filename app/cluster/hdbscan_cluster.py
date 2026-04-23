import hdbscan
import numpy as np

def run_hdbscan(embeddings, min_cluster_size=2):
    """Phân cụm bài báo dựa trên hdbscan"""
    clusterer = hdbscan.HDBSCAN(
        min_cluster_size=min_cluster_size,
        metric="euclidean",
        prediction_data=True)
    labels = clusterer.fit_predict(embeddings)

    print("Clusters found:", len(set(labels)) - (1 if -1 in labels else 0))
    return labels