"""Hello route handler."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/hello")
async def hello() -> dict[str, str]:
    """Return a JSON greeting message.

    Returns:
        A dictionary with a single key "message" set to "hello".
    """
    return {"message": "hello"}
