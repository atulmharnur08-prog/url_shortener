from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse

from app.models.schema import URLRequest
from app.services.url_service import create_short_url, get_long_url, get_click_count

router = APIRouter()

BASE_URL = "http://127.0.0.1:8000"

@router.post("/shorten")
def shorten_url(request: URLRequest):
    short_code = create_short_url(request.long_url)

    return {
        "short_url": f"{BASE_URL}/{short_code}"
    }

@router.get("/{short_code}")
def redirect_url(short_code: str):
    long_url = get_long_url(short_code)

    if not long_url:
        raise HTTPException(status_code=404, detail="URL not found")

    return RedirectResponse(url=long_url)

@router.get("/stats/{short_code}")
def url_stats(short_code: str):
    clicks = get_click_count(short_code)

    if clicks is None:
        raise HTTPException(status_code=404, detail="URL not found")

    return {
        "click_count": clicks
    }