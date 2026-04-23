from typing import List, Dict
from app.summarization.llm import get_cluster_summarizer_llm
from app.summarization.prompt import SYSTEM_CLUSTER_PROMPT, build_cluster_prompt

def _safe_content_len(article: Dict) -> int:
    return len((article or {}).get("content", "") or "")

def select_top_articles(articles: List[Dict], max_articles: int = 3):
    """
    Nếu số bài < max_articles: giữ nguyên.
    Nếu >= max_articles: lấy max_articles bài có content dài nhất.
    """
    if len(articles) <= max_articles:
        return articles

    ranked = sorted(
        articles,
        key=_safe_content_len,
        reverse=True
    )

    return ranked[:max_articles]


def select_main_article(articles: List[Dict]):
    """Chọn bài báo dài nhất"""
    return max(articles,key=_safe_content_len)

def split_articles(articles: List[Dict]):
    """Chia các bài báo của 1 cụm thành 1 bài báo chính và những bài báo khác"""
    main_article = select_main_article(articles)
    other_articles = [a for a in articles if a != main_article]
    return main_article, other_articles

def summarize_cluster(cluster_id: int, articles: List[Dict]):
    """Tóm tắt bài của cluster"""
    if not articles:
        raise ValueError("Cluster has no articles")

    llm = get_cluster_summarizer_llm()

    # Chọn ra 3 bài content dài nhất để tóm tắt
    selected_articles = select_top_articles(articles, max_articles=3)
    main_article, other_articles = split_articles(selected_articles)

    user_prompt = build_cluster_prompt(cluster_id, main_article, other_articles)
    response = llm.invoke(
        [
            (
                "system",
                SYSTEM_CLUSTER_PROMPT
            ),
            (
                "user",
                user_prompt
            )
        ]
    )

    return response.dict()


def summarize_all_clusters(clusters: Dict[int, List[Dict]]):

    """ Xử lý toàn bộ cluster
    Input:
    {
        cluster_id: [articles]
    }
    """

    results = []

    for cluster_id, articles in clusters.items():
        if cluster_id == -1:
            continue
        print(f"Summarizing cluster {cluster_id}")

        summary = summarize_cluster(cluster_id, articles)
        results.append(summary)

    return results

