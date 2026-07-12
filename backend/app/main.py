from __future__ import annotations
import hispan_shield_guardian  # noqa: F401

import uuid
import asyncio
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.logging import configure_logging, get_logger
from app.core.middleware import RateLimitMiddleware
from app.core.waf import WAFSecurityHeadersMiddleware

configure_logging(settings.LOG_LEVEL, settings.ENVIRONMENT)


@asynccontextmanager
async def app_lifespan(app: FastAPI):
    from app.core.events_bus import event_bus
    from app.core.token_blacklist import token_blacklist as tb
    from app.core.rate_limiter import rate_limiter
    from app.db.session import get_redis_pool, close_connections
    from app.db.init_db import create_all_tables, seed_admin_user
    import os

    # Ensure storage directories exist before startup
    for path in [
        settings.EVIDENCE_STORAGE_PATH,
        settings.REPORTS_STORAGE_PATH,
        settings.LOGS_PATH,
    ]:
        os.makedirs(path, exist_ok=True)

    # Bootstrap schema in dev/test only — production must use Alembic
    if not settings.is_production:
        try:
            await create_all_tables()
            await seed_admin_user()
        except Exception as exc:  # noqa: BLE001
            from app.core.logging import get_logger
            get_logger("main").error("startup_db_init_failed", error=str(exc))

    await event_bus.initialize()

    async def wait_for_redis(max_retries=5, delay=2):
        for i in range(max_retries):
            try:
                redis = await get_redis_pool()
                await redis.ping()
                return redis
            except Exception:
                if i < max_retries - 1:
                    await asyncio.sleep(delay * (2 ** i))
        raise RuntimeError("Redis not available after retries")

    try:
        redis_client = await wait_for_redis()
        tb._redis = redis_client
        rate_limiter._redis = redis_client
    except Exception as exc:  # noqa: BLE001
        from app.core.logging import get_logger
        get_logger("main").warning("redis_unavailable_at_startup", error=str(exc))

    yield

    await event_bus.shutdown()
    try:
        await close_connections()
    except Exception:  # noqa: BLE001
        pass


app = FastAPI(
    title="Atalaya OSINT Platform",
    description="Open-source intelligence operations platform — State-grade intelligence collection, analysis, and reporting",
    version="2.0.0",
    lifespan=app_lifespan,
    docs_url="/api/docs" if not settings.is_production else None,
    redoc_url="/api/redoc" if not settings.is_production else None,
    openapi_url="/api/openapi.json" if not settings.is_production else None,
)

# CORS — never wildcard in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset", "X-Request-ID"],
)

app.add_middleware(RateLimitMiddleware)
app.add_middleware(WAFSecurityHeadersMiddleware)

if settings.is_production:
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.ALLOWED_HOSTS)


@app.middleware("http")
async def add_request_id(request: Request, call_next: Any) -> Any:
    import structlog
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id
    request.state.tenant_id = settings.DEFAULT_TENANT_ID
    request.state.classification = settings.DEFAULT_CLASSIFICATION
    structlog.contextvars.clear_contextvars()
    structlog.contextvars.bind_contextvars(correlation_id=request_id)
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


@app.middleware("http")
async def metrics_middleware(request: Request, call_next: Any) -> Any:
    import time
    from app.core.metrics import http_requests, http_request_duration
    path = request.url.path
    method = request.method
    start = time.monotonic()
    response = await call_next(request)
    duration = time.monotonic() - start
    status_group = f"{response.status_code // 100}xx"
    http_requests.labels(method=method, path=path, status=status_group).inc()
    http_request_duration.labels(method=method, path=path).observe(duration)
    return response


@app.middleware("http")
async def security_checks(request: Request, call_next: Any) -> Any:
    from app.core.bruteforce import BruteForceProtector

    client_ip = request.client.host if request.client else "unknown"

    if BruteForceProtector.is_ip_blocked(client_ip):
        return JSONResponse(
            status_code=403,
            content={"detail": "IP address temporarily blocked due to suspicious activity"},
        )

    user_agent = request.headers.get("user-agent", "")
    if not user_agent:
        return JSONResponse(
            status_code=400,
            content={"detail": "User-Agent header is required"},
        )

    return await call_next(request)


@app.exception_handler(404)
async def not_found_handler(request: Request, exc: Any) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": "Not found", "path": str(request.url.path)},
    )


@app.exception_handler(429)
async def rate_limit_handler(request: Request, exc: Any) -> JSONResponse:
    return JSONResponse(
        status_code=429,
        content={"detail": "Rate limit exceeded. Please try again later."},
    )


@app.exception_handler(500)
async def server_error_handler(request: Request, exc: Any) -> JSONResponse:
    from app.core.logging import get_logger
    logger = get_logger("main")
    logger.error("unhandled_exception", path=str(request.url.path), error=str(exc))
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"},
    )


@app.get("/", include_in_schema=False)
async def root() -> dict[str, str]:
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "environment": settings.ENVIRONMENT,
    }


@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, Any]:
    from app.db.session import check_database_connection, check_redis_connection
    import time as _time

    from app.core.metrics import db_up, redis_up

    db_ok = await check_database_connection()
    redis_ok = await check_redis_connection()

    db_up.set(1 if db_ok else 0)
    redis_up.set(1 if redis_ok else 0)

    overall = "healthy" if (db_ok and redis_ok) else "degraded"

    logger = get_logger("health")
    logger.info("health_check", status=overall, database=db_ok, redis=redis_ok)

    return {
        "status": overall,
        "version": settings.APP_VERSION,
        "timestamp": _time.time(),
        "checks": {
            "database": "ok" if db_ok else "error",
            "redis": "ok" if redis_ok else "error",
        },
    }


@app.get("/metrics", tags=["Observability"])
async def metrics() -> Any:
    from app.core.metrics import metrics_response
    return metrics_response()


@app.get("/health/ready", tags=["Health"])
async def readiness_check() -> dict[str, Any]:
    from app.db.session import check_database_connection, check_redis_connection
    from app.core.events_bus import event_bus

    db_ok = await check_database_connection()
    redis_ok = await check_redis_connection()
    kafka_ok = event_bus._kafka_producer is not None if event_bus._initialized else True

    all_ok = db_ok and redis_ok and kafka_ok

    return {
        "ready": all_ok,
        "checks": {
            "database": db_ok,
            "redis": redis_ok,
            "kafka": kafka_ok,
        },
    }


# Register API router
from app.api.v1.router import api_router  # noqa: E402

app.include_router(api_router, prefix="/api/v1")
