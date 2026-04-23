from app.utils.loader import load_vectors
from app.cluster.hdbscan_cluster import run_hdbscan
from app.cluster.noise_handler import assign_noise_to_clusters
from app.utils.saver import save_clusters
import numpy as np

def cluster_articles():
    print("Start clustering")
    embeddings, metadata = load_vectors()

    labels = run_hdbscan(np.asarray(embeddings), min_cluster_size=2)
    labels = assign_noise_to_clusters(embeddings, labels, threshold=0.4)

    save_clusters(labels, metadata)

    print("Clustering done")
