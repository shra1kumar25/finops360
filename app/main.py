
from fastapi import FastAPI

from app import models
from app.database import Base, engine
from app.routers.cloud_accounts import router as cloud_account_router


app = FastAPI(
    title="FinOps360",
    description="Cloud Cost Optimization Platform API",
    version="1.0.0"
)

# Create database tables automatically
Base.metadata.create_all(bind=engine)

# Register API routers
app.include_router(cloud_account_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to FinOps360",
        "status": "Application is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "FinOps360"
    }


@app.get("/api/v1/info")
def application_info():
    return {
        "application": "FinOps360",
        "version": "1.0.0",
        "description": "Cloud Cost Optimization Platform"
    }

