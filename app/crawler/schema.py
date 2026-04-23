from dataclasses import dataclass
from datetime import datetime

@dataclass
class NewsArticle:
    id_news: str
    title: str
    description: str
    content: str
    publish_date: datetime
    link: str
    source: str