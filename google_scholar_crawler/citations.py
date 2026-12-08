"""Fetch the Google Scholar profile's total citations through SerpApi."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


API_KEY = os.environ.get("SERPAPI_API_KEY")
AUTHOR_ID = "tXfte3UAAAAJ"
OUTPUT = Path(__file__).parent / "results" / "gs_data.json"


def fetch_total_citations():
    if not API_KEY:
        raise RuntimeError("SERPAPI_API_KEY is missing from the GitHub Actions secrets.")

    query = urlencode(
        {
            "engine": "google_scholar_author",
            "author_id": AUTHOR_ID,
            "hl": "en",
            "api_key": API_KEY,
        }
    )
    request = Request(
        f"https://serpapi.com/search.json?{query}",
        headers={"User-Agent": "JiamingZhuoHomepage/1.0"},
    )
    try:
        with urlopen(request, timeout=30) as response:
            payload = json.load(response)
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"SerpApi request failed: {exc}") from exc

    if payload.get("error"):
        raise RuntimeError(f"SerpApi error: {payload['error']}")

    table = payload.get("cited_by", {}).get("table", [])
    for row in table:
        citations = row.get("citations")
        if citations and isinstance(citations.get("all"), int):
            return citations["all"]
    raise RuntimeError("SerpApi response did not contain the total citation count.")


def main():
    result = {
        "citedby": fetch_total_citations(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result) + "\n", encoding="utf-8")
    print(f"Updated total citations: {result['citedby']}")


if __name__ == "__main__":
    main()
