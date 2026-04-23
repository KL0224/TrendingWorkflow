from datetime import timedelta, datetime

# Link news web with category technology
RSS_URL_VNEXPRESS = "https://vnexpress.net/rss/khoa-hoc-cong-nghe.rss"
RSS_URL_TUOITRE = "https://tuoitre.vn/rss/cong-nghe.rss"

# Database MongoDB for save news from crawler web
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "news_db"
COLLECTION_NAME = "technology_news_7_day"

# Json data from crawler web
CRAWLER_JSON = "app/data/technology_news.json"

# time the article needs crawler
DAYS_LIMIT = 7
NOW = datetime.utcnow()
DATE_THRESHOLD = NOW - timedelta(days=DAYS_LIMIT)

# threshold for articles in the same cluster
SIMILARITY_THRESHOLD = 0.9

# threhold for short new
MIN_CONTENT_LENGTH = 200

# Faiss vector save vector embedding of news and metadata
FAISS_INDEX_PATH = "app/vector_store/faiss_index.bin"
METADATA_PATH = "app/vector_store/metadata.pkl"

# File cluster
CLUSTERED_ARTICLES_FILE = "app/data/clustered_articles.pkl"

# File summary cluster
SUMMARY_CLUSTERS_PATH = "app/data/cluster_summaries.json"

# File report
REPORT_JSON_PATH = "app/data/weekly_report.json"
REPORT_MD_PATH = "app/data/weekly_report.md"

# Embedding
MODEL_EMBEDDING = "BAAI/bge-m3"

# LLM
MODEL_NAME = "models/gemini-3-flash-preview"
TEMPERATURE = 0.3
MAX_OUTPUT_TOKENS = 4096