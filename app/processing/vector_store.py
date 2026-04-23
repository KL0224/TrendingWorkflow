import faiss
import numpy as np
import pickle
from app.config.config import FAISS_INDEX_PATH, METADATA_PATH

def save_to_faiss(embeddings, articles):
    """Lưu dữ liệu embedding vào faiss và lưu metadata"""
    embeddings = np.asarray(embeddings)
    dim = embeddings.shape[1]

    index = faiss.IndexFlatIP(dim)
    index.add(embeddings)
    faiss.write_index(index, FAISS_INDEX_PATH)

    with open(METADATA_PATH, "wb") as f:
        pickle.dump(articles, f)

    print("Saved to FAISS")