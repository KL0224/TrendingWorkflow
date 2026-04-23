import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def assign_noise_to_clusters(embeddings, labels, threshold=0.5):
    """Gán những bài báo chưa được đưa vào 1 cluster bằng tính đo độ tương đồng cosine"""
    unique_clusters = [c for c in set(labels) if c != -1]

    if not unique_clusters:
        return labels

    centroids = {}

    for cluster_id in unique_clusters:
        indices = np.where(labels == cluster_id)[0]
        centroid = np.mean(embeddings[indices], axis=0)
        centroids[cluster_id] = centroid

    new_labels = labels.copy()
    for i in range(len(labels)):
        if labels[i] != -1:
            continue
        best_cluster = None
        best_distance = 999

        for cluster_id, centroid in centroids.items():
            sim = cosine_similarity([embeddings[i]],[centroid])[0][0]
            distance = 1 - sim
            if distance < best_distance:
                best_distance = distance
                best_cluster = cluster_id

        if best_distance < threshold:
            new_labels[i] = best_cluster

    return new_labels