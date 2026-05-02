from django.conf import settings
from elasticsearch import Elasticsearch


def get_es_client():
    kwargs = {
        "verify_certs": settings.ES_VERIFY_CERTS,
        "ssl_show_warn": False,
        "request_timeout": 30,
        "retry_on_timeout": True,
        "max_retries": 3,
    }

    if settings.ES_USERNAME and settings.ES_PASSWORD:
        kwargs["basic_auth"] = (settings.ES_USERNAME, settings.ES_PASSWORD)

    return Elasticsearch(settings.ES_HOST, **kwargs)


es = get_es_client()
