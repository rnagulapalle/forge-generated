"""Main FastAPI application entry point."""

from fastapi import FastAPI

from src.routes.hello import router as hello_router

app = FastAPI(title="FORGE API")

app.include_router(hello_router)
