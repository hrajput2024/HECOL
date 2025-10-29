from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter("ingest_requests_total", "Total ingest requests")
REQUEST_LATENCY = Histogram("ingest_request_latency_seconds", "Ingest latency")
