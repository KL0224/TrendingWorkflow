from FlagEmbedding import BGEM3FlagModel
from app.config.config import MODEL_EMBEDDING

model = BGEM3FlagModel(MODEL_EMBEDDING, use_fp16=True)

def embed_articles(articles):
    texts = [article["content"] for article in articles]

    outputs = model.encode(
        texts,
        batch_size=4,
        max_length=8192
    )

    return outputs['dense_vecs']