from __future__ import annotations

from prometheus_client import Counter, Gauge, Histogram
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import ContentStream, Response

# ── Queue metrics ────────────────────────────────────────────────────────
queue_enqueued = Counter(
    "atalaya_queue_enqueued_total",
    "Total jobs enqueued",
    ["job_type", "status"],
)

queue_latency = Histogram(
    "atalaya_queue_latency_seconds",
    "Job latency from creation to start",
    ["job_type"],
    buckets=(1, 5, 10, 30, 60, 120, 300, 600),
)

queue_duration = Histogram(
    "atalaya_queue_duration_seconds",
    "Job execution duration",
    ["job_type", "status"],
    buckets=(5, 10, 30, 60, 120, 300, 600, 1800),
)

queue_depth = Gauge(
    "atalaya_queue_depth",
    "Current number of jobs pending in queue",
    ["queue_name"],
)

queue_retries = Counter(
    "atalaya_queue_retries_total",
    "Total job retries",
    ["job_type"],
)

queue_dead_letter = Counter(
    "atalaya_queue_dead_letter_total",
    "Total jobs moved to dead-letter queue",
    ["job_type"],
)

# ── API metrics ───────────────────────────────────────────────────────────
http_requests = Counter(
    "atalaya_http_requests_total",
    "Total HTTP requests",
    ["method", "path", "status"],
)

http_request_duration = Histogram(
    "atalaya_http_request_duration_seconds",
    "HTTP request duration",
    ["method", "path"],
    buckets=(0.01, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10),
)

# ── Auth metrics ───────────────────────────────────────────────────────────
auth_failures = Counter(
    "atalaya_auth_failures_total",
    "Total authentication failures",
    ["reason"],
)

# ── DB / Redis health ──────────────────────────────────────────────────────
db_up = Gauge("atalaya_database_up", "Database connectivity (1 = up, 0 = down)")
redis_up = Gauge("atalaya_redis_up", "Redis connectivity (1 = up, 0 = down)")


def metrics_response() -> Response:
    return Response(
        content=generate_latest(),  # type: ignore[arg-type]
        media_type=CONTENT_TYPE_LATEST,
    )
