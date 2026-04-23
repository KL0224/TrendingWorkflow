import json
import faiss
import pickle
from pymongo import MongoClient
from app.config.config import MONGO_URI, DB_NAME, COLLECTION_NAME, FAISS_INDEX_PATH, METADATA_PATH, CLUSTERED_ARTICLES_FILE, SUMMARY_CLUSTERS_PATH


def load_from_json(path):
    """Load file json"""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("Loaded from JSON:",len(data))
    return data


def load_from_mongodb():
    """Load dữ liệu mongodb"""
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    data = list(collection.find({}))

    for item in data:
        item.pop("_id", None)

    print("Loaded from MongoDB:",len(data))

    return data

def load_vectors():
    """Load vectors embedding từ database faiss"""

    index = faiss.read_index(FAISS_INDEX_PATH)
    vectors = index.reconstruct_n(0, index.ntotal)

    with open( METADATA_PATH, "rb") as f:
        metadata = pickle.load(f)
    print("Loaded vectors:", len(metadata))

    return vectors, metadata

def load_clustered_articles():
    """Load dữ liệu clustered articles"""

    with open(CLUSTERED_ARTICLES_FILE, "rb") as f:
        data = pickle.load(f)

    print("Loaded articles:",len(data))
    return data

def load_cluster_summaries(path=SUMMARY_CLUSTERS_PATH):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)