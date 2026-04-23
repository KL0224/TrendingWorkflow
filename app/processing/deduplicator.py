import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from app.config.config import SIMILARITY_THRESHOLD

def remove_similar_articles(articles, embeddings):
    """Loại bỏ những bài báo có nội dung tương đồng đến hơn 90%"""
    keep_indices = []

    for i in range(len(embeddings)):
        duplicate = False
        for j in keep_indices:
            sim = cosine_similarity([embeddings[i]], [embeddings[j]])[0][0]
            if sim > SIMILARITY_THRESHOLD:
                duplicate = True
                break
        if not duplicate:
            keep_indices.append(i)

    filtered_articles = [articles[i] for i in keep_indices]
    filtered_embeddings = [embeddings[i] for i in keep_indices]

    print("After dedup:", len(filtered_articles))

    return filtered_articles, filtered_embeddings