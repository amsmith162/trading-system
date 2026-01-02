from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from shared_kernel.config import settings
import logging
import time

# Configure logging
logging.basicConfig(
    level=settings.log_level,
    format=settings.log_format
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Trade Booking Service",
    description="Handles lifecycle events for OTC Derivatives (Booking, Publishing, Status Updates).",
    version="1.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json",
)

# CORS Configuration - Using environment-based allowed origins
if settings.enable_cors:
    logger.info(f"CORS enabled with origins: {settings.allowed_origins}")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        allow_headers=["Content-Type", "Authorization", "Accept"],
    )
else:
    logger.warning("CORS is disabled")

# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all requests with timing information."""
    start_time = time.time()
    logger.info(f"{request.method} {request.url.path}")
    
    response = await call_next(request)
    
    duration = time.time() - start_time
    logger.info(
        f"{request.method} {request.url.path} completed in {duration:.2f}s - Status: {response.status_code}"
    )
    return response


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Handle unexpected exceptions gracefully."""
    logger.exception(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "An internal server error occurred"},
    )


@app.get("/health")
async def health_check():
    """Health check endpoint with environment information."""
    return {
        "status": "Healthy",
        "service": "TradeBookingService",
        "environment": settings.environment,
        "kafka_mock_mode": settings.kafka_mock_mode
    }

# Import API Router
from .api import routes
app.include_router(routes.router)

if __name__ == "__main__":
    import uvicorn
    logger.info(f"Starting Trade Booking Service on {settings.api_host}:{settings.booking_service_port}")
    if settings.kafka_mock_mode:
        logger.warning("⚠️  Kafka is running in MOCK MODE")
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.booking_service_port,
        reload=settings.is_development()
    )
