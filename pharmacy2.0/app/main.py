# from lib2to3.pytree import Base
import datetime

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import logging
from app.core.config import settings

from sqlalchemy import engine
from uvicorn import lifespan

# configure logging

# logging.basicConfig(level=logging.INFO)
# logging = logging.getLogger(__name__)

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#   """Lifespan context manager for startup and shutdown."""
#   # Startup
#
#   logging.info("Starting Pharmacy2.0 Management System")
#
#   # Create database tables...
#
#   async with engine.begin() as conn:
#     await conn.run_sync(Base.metadata.create_all)
#
#   f


app = FastAPI(
  title="Pharmacy API",
  version="1.0",
  description="Pharmacy API",
  docs_url="/api",
  redoc_url="/redoc",
  lifespan=lifespan.Lifespan()
)
app.add_middleware(
  CORSMiddleware,
  allow_origins=settings.CORS_ORIGINS,
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

@app.get("/")
async def root():
  return {
    "message": "Hello World"
  # "version": "1.0.0",
  # "docs": "/docs",
  # "redoc": "/redoc",
  }


@app.get("/health")
async def health_check():
  return {
    "status": "healthy",
    "timestamp": datetime.datetime.utcnow().isoformat()
  }
