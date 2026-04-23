import pickle
import json
from app.config.config import CLUSTERED_ARTICLES_FILE

def save_clusters(labels, metadata):
    """Lưu các cluster của bài báo vào trong file pickle để sau này có thể lấy ra nhanh"""
    for i, article in enumerate(metadata):
        article["cluster"] = int(labels[i])

    with open(CLUSTERED_ARTICLES_FILE, "wb") as f:
        pickle.dump(metadata, f)

    print("Clusters saved")

def save_cluster_summaries(summaries):
    """Lưu tóm tắt các cluster vào trong file json"""
    with open("cluster_summaries.json", "w", encoding="utf-8") as f:
        json.dump(summaries, f, indent=2, ensure_ascii=False)

    print("Saved cluster summaries")