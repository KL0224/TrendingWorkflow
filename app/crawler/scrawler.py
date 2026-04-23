import json
from pymongo import MongoClient
from app.crawler.vnexpress_crawler import crawl_vnexpress
from app.crawler.tuoitre_crawler import crawl_tuoitre
from app.config.config import MONGO_URI, DB_NAME, COLLECTION_NAME, CRAWLER_JSON


def save_to_mongodb(data):
    """Lưu các object json của bài báo vào trong mongodb"""

    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]
    collection.insert_many(data)

    print("Saved to MongoDB")

def save_to_json(data):
    """Lưu các object json của bài báo vào trong file json"""

    with open(CRAWLER_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4, default=str)

    print("Saved to JSON")


def scrawl():
    print("Đang xử lý trang báo vnexpress")
    vn_data = crawl_vnexpress()

    print("Đang xử lý trang báo tuổi trẽ")
    tt_data = crawl_tuoitre()

    all_data = vn_data + tt_data

    print("Đang lưu dữ liệu vào file json và mongodb")
    save_to_json(all_data)
    save_to_mongodb(all_data)

    print("Total articles:",len(all_data))
