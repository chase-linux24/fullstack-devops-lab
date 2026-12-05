import os

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query

load_dotenv()

MEILI_URL = os.environ["MEILI_URL"]
MEILI_SEARCH_KEY = os.environ["MEILI_SEARCH_KEY"]

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/search")
def search(q: str = Query(..., min_length=1, max_length=100)):
    try:
        response = httpx.post(
            f"{MEILI_URL}/indexes/tools/search",
            headers={"Authorization": f"Bearer {MEILI_SEARCH_KEY}"},
            json={"q": q, "limit": 10},
            timeout=5,
        )
        response.raise_for_status()
    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Search is unavailable")

    data = response.json()
    return {"query": q, "count": len(data["hits"]), "hits": data["hits"]}
