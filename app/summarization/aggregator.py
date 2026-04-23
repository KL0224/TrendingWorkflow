from app.summarization.schema import HighlightedNewsItem, WeeklyReportSchema, WeeklyReportLLMOutput
from app.summarization.llm import get_report_llm
from app.summarization.prompt import SYSTEM_PROMPT_REPORT, build_report_prompt

def extract_short_summary(text: str, max_len: int = 180) -> str:
    """Từ các summary của các cluster thì lấy 1 phần ký tự đầu cho phần tóm tắt ngắn của cluster"""
    text = text.strip()
    if len(text) <= max_len:
        return text
    return text[:max_len].rsplit(" ", 1)[0] + "..."

def build_highlighted_news(cluster_summaries):
    """Chuẩn bị highlighted news"""
    highlights = []

    for item in cluster_summaries:
        highlights.append(
            HighlightedNewsItem(
                summary=extract_short_summary(item["summary"]),
                url=item["representative_url"]
            )
        )

    return highlights

def format_weekly_report_markdown(report: dict) -> str:
    """Format weekly report markdown"""
    md = []

    md.append("# Weekly Tech Report\n")

    # Executive Summary
    md.append("## Executive Summary\n")
    md.append(report.get("executive_summary", "") + "\n")

    # Keywords
    md.append("## Trending Keywords\n")
    for kw in report.get("trending_keywords", []):
        md.append(f"- {kw}")
    md.append("")

    # Highlighted News
    md.append("## Highlighted News\n")
    for item in report.get("highlighted_news", []):
        md.append(f"- {item['summary']} ([source]({item['url']}))")

    return "\n".join(md)

def generate_weekly_report(cluster_summaries):
    """Tạo weekly report"""
    if not cluster_summaries:
        raise ValueError("No cluster summaries provided")

    llm = get_report_llm()

    user_prompt = build_report_prompt(cluster_summaries)

    response = llm.invoke(
        [
            ("system", SYSTEM_PROMPT_REPORT),
            ("user", user_prompt)
        ]
    )

    llm_output = WeeklyReportLLMOutput(**response.dict())

    highlights = build_highlighted_news(cluster_summaries)
    final_report = WeeklyReportSchema(
        executive_summary=llm_output.executive_summary,
        trending_keywords=llm_output.trending_keywords,
        highlighted_news=highlights
    )

    return final_report.dict()