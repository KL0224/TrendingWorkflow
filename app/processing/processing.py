from app.utils.loader import load_from_json, load_from_mongodb
from app.processing.cleaner import clean_articles
from app.processing.embedding import embed_articles
from app.processing.deduplicator import remove_similar_articles
from app.processing.vector_store import save_to_faiss


def process_article():
    print("Start processing pipeline")

    print("Đang load dữ liệu từ mongodb")
    articles = load_from_mongodb()

    print("Đang làm sạch bài báo")
    articles = clean_articles(articles)

    print("Đang embedding bài báo")
    embeddings = embed_articles(articles)

    print("Loại bỏ những bài báo trùng lập")
    articles, embeddings = remove_similar_articles( articles, embeddings)

    # Lưu trong vector database
    print("Lưu dữ liệu trong faiss")
    save_to_faiss(embeddings, articles)
    print("Pipeline done")

