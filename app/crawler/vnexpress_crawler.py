import requests
import feedparser
from bs4 import BeautifulSoup
from app.crawler.schema import NewsArticle
from app.config.config import DATE_THRESHOLD, RSS_URL_VNEXPRESS
from app.utils.utils import (
    generate_id,
    parse_date,
    is_within_last_days,
    clean_html_content
)

def extract_content(link):
    """Trích xuất content của bài báo từ trang html của bài báo"""
    response = requests.get(link)
    soup = BeautifulSoup(response.text,"html.parser")

    article = soup.find("article", class_="fck_detail")

    if not article:
        return ""

    return clean_html_content(str(article))

def crawl_vnexpress():
    """Crawl dữ liệu từ trang báo VnExpress với danh mục là khoa học - công nghệ và trả về các object json"""

    articles = []
    feed = feedparser.parse(RSS_URL_VNEXPRESS)

    for entry in feed.entries:

        publish_date = parse_date(entry.published)

        if not is_within_last_days(publish_date, DATE_THRESHOLD):
            continue

        link = entry.link

        content = extract_content(link)

        article = NewsArticle(
            id_news=generate_id(link),
            title=entry.title,
            description=entry.summary,
            content=content,
            publish_date=publish_date,
            link=link,
            source="vnexpress"
        )

        articles.append(article.__dict__)

    return articles