import re
import html
from app.config.config import MIN_CONTENT_LENGTH

def normalize_text(text):
    """Chuẩn hóa nội dung bài báo"""
    if not text:
        return ""

    # 1. Decode HTML entities (&nbsp;, &amp;...)
    text = html.unescape(text)

    # 2. Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # 3. Remove ký tự đặc biệt ẩn (zero-width, \xa0...)
    text = re.sub(r"[\u200b\u200c\u200d\xa0]", " ", text)

    # 4. Lowercase
    text = text.lower()

    # 5. Remove ký tự không cần thiết (giữ chữ + số + dấu câu cơ bản)
    text = re.sub(r"[^\w\s.,!?;:()\-]", " ", text)

    # 6. Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def is_valid_article(article):
    content = article["content"]

    if content is None:
        return False

    if len(content) < MIN_CONTENT_LENGTH:
        return False

    return True


def clean_articles(articles):
    """Loại bỏ các bài không chứa content hoặc độ dài ít hơn MIN_CONTENT_LENGTH ký tự - đồng thời chuẩn hóa text"""
    cleaned = []

    for article in articles:
        if not is_valid_article(article):
            continue
        article["content"] = normalize_text(article["content"])
        cleaned.append(article)

    print("After cleaning:",len(cleaned))

    return cleaned