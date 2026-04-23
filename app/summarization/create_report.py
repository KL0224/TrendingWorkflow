import json
from app.config.config import REPORT_JSON_PATH, REPORT_MD_PATH
from app.utils.loader import load_clustered_articles
from app.utils.utils import group_by_cluster
from app.summarization.cluster_summarizer import summarize_all_clusters
from app.summarization.aggregator import generate_weekly_report, format_weekly_report_markdown
from app.utils.saver import save_cluster_summaries

def create_report():
    print("Start summarization pipeline")
    articles = load_clustered_articles()
    clusters = group_by_cluster(articles)
    print("Total clusters:", len(clusters))
    cluster_summaries = summarize_all_clusters(clusters)
    save_cluster_summaries(cluster_summaries)

    weekly_report = generate_weekly_report(cluster_summaries)

    with open(REPORT_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(weekly_report, f, indent=2, ensure_ascii=False)

    markdown = format_weekly_report_markdown(weekly_report)
    with open(REPORT_MD_PATH, "w", encoding="utf-8") as f:
        f.write(markdown)

    print("Saved weekly report (.json and .md)")
    print("Summarization pipeline done")
