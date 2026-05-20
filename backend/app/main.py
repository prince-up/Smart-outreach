import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.database import MongoDB
from app.middleware.auth import JWTAuthMiddleware, ErrorHandlingMiddleware
from app.routes import auth, users, contacts, emails

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

settings = get_settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan management"""
    # Startup
    logger.info("🚀 Starting ReachIQ Backend...")
    MongoDB.connect_db()
    yield
    # Shutdown
    logger.info("🛑 Shutting down ReachIQ Backend...")
    MongoDB.close_db()

# Create FastAPI app
app = FastAPI(
    title="ReachIQ - AI-Powered HR Outreach",
    description="Smart email automation platform for job seekers",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add custom middleware
app.add_middleware(ErrorHandlingMiddleware)
app.add_middleware(JWTAuthMiddleware)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(contacts.router)
app.include_router(emails.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to ReachIQ API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "ReachIQ Backend"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.SERVER_HOST,
        port=settings.SERVER_PORT,
        reload=True
    )
