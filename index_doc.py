from elasticsearch import Elasticsearch
import os
from extract_text import extract_text

ES_HOST = os.getenv("ES_HOST", "https://localhost:9200")
ES_USERNAME = os.getenv("ES_USERNAME", "elastic")
ES_PASSWORD = os.getenv("ES_PASSWORD", "")

kwargs = {
    "verify_certs": False,
    "ssl_show_warn": False,
}
if ES_USERNAME and ES_PASSWORD:
    kwargs["basic_auth"] = (ES_USERNAME, ES_PASSWORD)

es = Elasticsearch(ES_HOST, **kwargs)
es.indices.delete(index="documents", ignore=[400, 404])
print("✅ Index deleted")

print(es.info())


INDEX_NAME = "documents"
DOC_PATH = "documents"

def create_index():
    if not es.indices.exists(index=INDEX_NAME):
        es.indices.create(index=INDEX_NAME)

def index_documents():
    for filename in os.listdir(DOC_PATH):
        filepath = os.path.join(DOC_PATH, filename)

        if os.path.isfile(filepath):
            content = extract_text(filepath)

            if content.strip() == "":
                continue

            doc = {
                "filename": filename,
                "content": content
            }

            es.index(
                index=INDEX_NAME,
                id=filename,
                document=doc
            )

            print(f"✅ Indexed: {filename}")

if __name__ == "__main__":
    create_index()
    index_documents()
