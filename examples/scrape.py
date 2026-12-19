"""Print a page as Markdown. Run with Python 3 and an optional public URL."""

import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ENDPOINT = "https://api.context.dev/v1/web/scrape"


def scrape(url):
    body = {
        "url": url,
        "formats": {"markdown": True},
        "sharedParams": {"mainContentOnly": True},
    }
    headers = {"Content-Type": "application/json"}
    key = os.getenv("CONTEXT_DEV_API_KEY")
    if key:
        headers["Authorization"] = f"Bearer {key}"

    request = Request(ENDPOINT, data=json.dumps(body).encode(), headers=headers)
    with urlopen(request, timeout=60) as response:
        page = json.load(response)

    markdown = page["markdown"]
    if not markdown["success"]:
        raise RuntimeError(markdown.get("message") or "Markdown unavailable")
    return markdown["data"]


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://docs.context.dev/scrape/overview"
    try:
        print(scrape(target))
    except HTTPError as error:
        sys.exit(f"HTTP {error.code}: {error.read().decode(errors='replace')}")
    except (URLError, TimeoutError, RuntimeError, ValueError) as error:
        sys.exit(str(error))
