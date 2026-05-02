from elasticsearch import Elasticsearch
import os

ES_HOST = os.getenv("ES_HOST", "https://localhost:9200")
ES_USERNAME = os.getenv("ES_USERNAME", "elastic")
ES_PASSWORD = os.getenv("ES_PASSWORD", "")

kwargs = {"verify_certs": False}
if ES_USERNAME and ES_PASSWORD:
    kwargs["basic_auth"] = (ES_USERNAME, ES_PASSWORD)

es = Elasticsearch(ES_HOST, **kwargs)

INDEX_NAME = "documents"

def search(query):
    body = {
        "query": {
            "match": {
                "content": query
            }
        }
    }

    res = es.search(index=INDEX_NAME, body=body)

    for hit in res["hits"]["hits"]:
        print(hit["_source"]["filename"], hit["_score"])

if __name__ == "__main__":
    while True:
        q = input("\n🔍 Search (or 'exit'): ")

        if q == "exit":
            break

        search(q)
