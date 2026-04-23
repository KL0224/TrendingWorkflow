from app.crawler.scrawler import scrawl
from app.processing.processing import process_article
from app.cluster.cluster import cluster_articles
from app.summarization.create_report import create_report
import os


def run_pipeline():
    print("=== START END-TO-END PIPELINE ===")
    print("Tạo thư mục chứa dữ liệu")
    os.makedirs("app/data", exist_ok=True)
    os.makedirs("app/vector_store", exist_ok=True)

    print("\n[1/4] Crawling data")
    scrawl()

    print("\n[2/4] Processing data")
    process_article()

    print("\n[3/4] Clustering data")
    cluster_articles()

    print("\n[4/4] Creating weekly report")
    create_report()

    print("\n=== PIPELINE COMPLETED SUCCESSFULLY ===")

if __name__ == "__main__":
    run_pipeline()
