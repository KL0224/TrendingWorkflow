from pydantic import BaseModel
from typing import List


class HighlightedNewsItem(BaseModel):
    summary: str
    url: str

class WeeklyReportLLMOutput(BaseModel):
    executive_summary: str
    trending_keywords: List[str]


class ClusterSummarySchema(BaseModel):
    cluster_id: int
    summary: str
    keywords: List[str]
    representative_url: str


class WeeklyReportSchema(BaseModel):
    executive_summary: str
    trending_keywords: List[str]
    highlighted_news: List[HighlightedNewsItem]