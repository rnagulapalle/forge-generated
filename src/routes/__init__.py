"""Route module exports."""

from src.routes.hello import router as hello_router

__all__: list[str] = ["hello_router"]
