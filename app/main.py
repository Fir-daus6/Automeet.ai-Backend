import time
from fastapi import FastAPI, status, Request
from fastapi.responses import RedirectResponse
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from contextlib import asynccontextmanager
from dotenv import load_dotenv

load_dotenv()

from app.core.config import settings
from app.core.loggers import app_logger as logger

# Main API router (all v1 routes)
from app.api.v1.router import router as api_router



@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(
        f"Starting Automeet API v{settings.API_VERSION} in {settings.ENV} environment"
    )

    try:
        yield
    finally:
        logger.info("Shutting down Automeet API")



app = FastAPI(
    title="Automeet AI API",
    description="Meeting management system (users, meetings, notes, transcripts, roles)",
    version=settings.API_VERSION,
    contact=settings.CONTACT,
    license_info=settings.LICENSE_INFO,
    openapi_tags=settings.OPENAPI_TAGS,
    servers=settings.OPENAPI_SERVERS,
    lifespan=lifespan,

    # ENABLE DEFAULT DOCS
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# CORS
cors_origins = (
    settings.ALLOWED_HOSTS
    if isinstance(settings.ALLOWED_HOSTS, list)
    else settings.ALLOWED_HOSTS.split(",")
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Compression
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Trusted Hosts
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=[
        "localhost",
        "127.0.0.1",
        "*.automeet.ai",
    ],
)


# Logging Middleware
class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()

        logger.info(f"➡️ {request.method} {request.url.path}")

        response = await call_next(request)

        duration = round((time.time() - start_time) * 1000, 2)

        logger.info(
            f"⬅ {request.method} {request.url.path} "
            f"- {response.status_code} ({duration} ms)"
        )

        return response


app.add_middleware(LoggingMiddleware)



@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/docs")



@app.get("/ready", status_code=status.HTTP_200_OK)
async def ready():
    logger.info("Automeet API is ready")
    return {"status": "ready"}



app.include_router(api_router, prefix="/api/v1")