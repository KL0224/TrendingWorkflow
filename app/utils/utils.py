import hashlib
import re
from datetime import timezone
from dateutil import parser
from bs4 import BeautifulSoup
from collections import defaultdict

def generate_id(link: str):
    return hashlib.md5(link.encode()).hexdigest()


def parse_date(date_string):
    """Xử lý trường hợp ngày khi crawl dữ liệu"""
    if not date_string:
        return None

    try:
        # Normalize các dạng timezone kiểu "GMT+7"
        date_string = re.sub(r"GMT\+(\d+)", lambda m: f"+{int(m.group(1)):02d}00", date_string)
        date_string = re.sub(r"GMT\-(\d+)", lambda m: f"-{int(m.group(1)):02d}00", date_string)

        dt = parser.parse(date_string)

        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)

        return dt

    except Exception as e:
        print(f"[parse_date ERROR] {date_string} -> {e}")
        return None


def is_within_last_days(publish_date, threshold):
    """Xác định bài báo trong khoảng thời gian để crawl"""
    if publish_date is None:
        return False

    if publish_date.tzinfo is None:
        publish_date = publish_date.replace(tzinfo=timezone.utc)

    if threshold.tzinfo is None:
        threshold = threshold.replace(tzinfo=timezone.utc)

    return publish_date >= threshold


def clean_html_content(html):
    """Tạo content cho bài báo khi crawl trên trang html"""
    if html is None:
        return ""

    if not isinstance(html, str):
        html = str(html)

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    paragraphs = soup.find_all("p")

    content = "\n".join(
        p.get_text(strip=True)
        for p in paragraphs
    )

    return content

def group_by_cluster(articles):
    """Chuẩn bị tập các bài báo của cùng 1 trừ cluster nhiễu (-1)"""
    clusters = defaultdict(list)
    for article in articles:
        cluster_id = article["cluster"]
        if cluster_id == -1:
            continue
        clusters[cluster_id].append(article)

    return clusters

def select_representative_article(articles):
    """Lấy bài báo dài nhất của cluster làm đại diện"""
    return max(articles, key=lambda x: len(x["content"]))