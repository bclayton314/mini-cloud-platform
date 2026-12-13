
import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from apps.platform_api.config import get_settings
from apps.platform_api.logging_config import configure_logging


SERVICE_NAME = "platform-api"
SERVICE_VERSION = "0.2.0"


def create_app(settings=None):

    @asynccontextmanager
    async def lifespan(application):
        application.state.ready = False

        config = (
            settings
            if settings is not None
            else get_settings()
        )

        application.state.settings = config

        logger = configure_logging(config.log_level)

        logger.info(
            "application_started",
            extra={"environment": config.environment},
        )

        application.state.ready = True

        try:
            yield
        finally:
            application.state.ready = False

            logger.info(
                "application_stopped",
                extra={"environment": config.environment},
            )

    application = FastAPI(
        title="Mini Cloud Platform API",
        description="Core API service for the Mini Cloud Platform.",
        version=SERVICE_VERSION,
        lifespan=lifespan,
    )

    application.state.ready = False

    @application.middleware("http")
    async def log_requests(request: Request, call_next):
        start = time.perf_counter()

        response = await call_next(request)

        duration = (time.perf_counter() - start) * 1000

        logger = logging.getLogger("platform-api")

        route = request.scope.get("route")
        path = getattr(route, "path", "<unmatched>")

        logger.info(
            "request_completed",
            extra={
                "environment": (
                    request.app.state.settings.environment
                ),
                "method": request.method,
                "path": path,
                "status_code": response.status_code,
                "duration_ms": round(duration, 2),
            },
        )

        return response

    @application.get("/")
    def root():
        return {
            "service": SERVICE_NAME,
            "version": SERVICE_VERSION,
            "message": "Mini Cloud Platform is running",
        }

    @application.get("/health")
    def health():
        return {
            "status": "healthy",
            "service": SERVICE_NAME,
        }

    @application.get("/live")
    def live():
        return {
            "status": "alive",
            "service": SERVICE_NAME,
        }

    @application.get("/ready")
    def ready(request: Request):
        if not request.app.state.ready:
            return JSONResponse(
                status_code=503,
                content={
                    "status": "not_ready",
                    "service": SERVICE_NAME,
                },
            )

        return {
            "status": "ready",
            "service": SERVICE_NAME,
        }

    return application


app = create_app()
