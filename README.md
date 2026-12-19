<a href="https://www.context.dev/web-scraping-api"><img src=".github/assets/web-scrape-api.png" alt="Context.dev Web Scrape API showing a documentation page converted to Markdown" width="100%"></a>

<p align="center">
  <a href="#quickstart"><strong>Try without a key</strong></a> ·
  <a href="https://www.context.dev/dashboard/api-keys">Get an API key</a> ·
  <a href="https://docs.context.dev/api-reference/web-scraping/scrape">API reference</a> ·
  <a href="https://www.context.dev/pricing">Pricing</a>
</p>

# Web Scrape API

The [Context.dev Web Scrape API](https://www.context.dev/web-scraping-api) turns a URL into Markdown, rendered HTML, structured JSON, or a screenshot. You can request several formats in one browser visit, even when JavaScript loads the content.

This guide uses a single task throughout. Take a documentation page, save the text for search, then extract the HTTP method, endpoint URL, and supported formats for an API catalog.

[Quickstart](#quickstart) · [Python](#web-scraping-in-python) · [JavaScript](#web-scraping-in-javascript) · [Output formats](#output-formats) · [JSON extraction](#extract-structured-json-from-a-web-page) · [Screenshots](#save-a-screenshot) · [FAQ](#faq)

## Quickstart

Run this cURL command to scrape a public page. Basic Markdown and HTML requests [work without an API key](https://docs.context.dev/keyless) and are rate limited.

```bash
curl -fsS https://api.context.dev/v1/web/scrape \
  -H 'Content-Type: application/json' \
  -d '{
    "url": "https://docs.context.dev/scrape/overview",
    "formats": { "markdown": true },
    "sharedParams": { "mainContentOnly": true }
  }'
```

Look for `markdown.data` in the JSON response. With [jq](https://jqlang.org/) installed, append `| jq -er '.markdown | select(.success) | .data'` to the command to print just the text.

An abbreviated response looks like this.

```json
{
  "url": "https://docs.context.dev/scrape/overview",
  "markdown": {
    "requested": true,
    "success": true,
    "data": "# Scrape Anything\n\n…"
  }
}
```

For production use, screenshots, or schema-based extraction, [create an API key](https://www.context.dev/dashboard/api-keys) and set `CONTEXT_DEV_API_KEY` in your environment. The scripts below send it as a bearer token when present. Keep the key in server-side code.

## Web scraping in Python

Use [scrape.py](examples/scrape.py) to save the main text of a page as Markdown. The script uses the Python 3 standard library and removes navigation, headers, footers, and sidebars with `mainContentOnly`.

```bash
git clone https://github.com/context-dot-dev/web-scrape-api.git
cd web-scrape-api
python3 examples/scrape.py https://docs.context.dev/scrape/overview > page.md
```

For a documentation search index, split `page.md` at headings and keep the source URL with each section. That gives each search result a link back to the original page.

## Web scraping in JavaScript

Run [scrape.mjs](examples/scrape.mjs) with Node.js 18 or later from the repository root. The script uses built-in `fetch` to request Markdown and HTML together.

```bash
node examples/scrape.mjs https://docs.context.dev/scrape/overview > page.json
```

The script writes a JSON object with `url`, `title` when available, and each successful output as a string. Use `markdown` for indexing and `html` to look up details such as anchor IDs. If one format fails, the script keeps the other, reports the error on stderr, and exits with a nonzero status.

## Output formats

Set the flags you need in `formats`. The table shows the fields in the [HTTP response](https://docs.context.dev/scrape/overview#read-the-response) before any processing by the examples.

| Goal | Request flag | Read from | API key |
| --- | --- | --- | --- |
| [Convert a URL to Markdown](https://docs.context.dev/scrape/markdown) | `markdown` | `markdown.data` | Optional |
| [Get rendered HTML](https://docs.context.dev/scrape/html) | `html` | `html.data` | Optional |
| [Extract fields with JSON Schema](https://docs.context.dev/scrape/json) | `json` | `json.data` | Required |
| [Capture a screenshot](https://docs.context.dev/scrape/screenshot) | `screenshot` | `screenshot.data` | Required |
| [List images and alt text](https://docs.context.dev/scrape/images) | `images` | `images.data` | Required |

## Extract structured JSON from a web page

To build an API catalog, define one record per reference page. [extract-endpoint.json](examples/extract-endpoint.json) asks for the method, full endpoint URL, and list of output formats. It also requests Markdown so you can check the extracted fields against the source.

From the repository root, run this command with your API key set.

```bash
curl -fsS https://api.context.dev/v1/web/scrape \
  -H "Authorization: Bearer ${CONTEXT_DEV_API_KEY:?Set CONTEXT_DEV_API_KEY}" \
  -H 'Content-Type: application/json' \
  --data-binary @examples/extract-endpoint.json
```

Check `json.success` before using `json.data`. For this page, `json.data.method` should be `POST` and `json.data.url` should be `https://api.context.dev/v1/web/scrape`. If `json.isTruncated` is true, review the list of formats for omissions.

When every page uses the same markup, you can also [extract fields with CSS selectors](https://docs.context.dev/scrape/parse-fields). This works well for repeated elements such as a version label or a table of parameters.

## Save a screenshot

A screenshot preserves details that Markdown can lose, such as the layout of an interactive request builder. This example requires an API key and Python 3. It decodes the image data URL and writes `page.png`.

```bash
curl -fsS https://api.context.dev/v1/web/scrape \
  -H "Authorization: Bearer ${CONTEXT_DEV_API_KEY:?Set CONTEXT_DEV_API_KEY}" \
  -H 'Content-Type: application/json' \
  -d '{
    "url": "https://docs.context.dev/scrape/overview",
    "formats": { "screenshot": true },
    "screenshotParams": { "format": "png" }
  }' | python3 -c '
import base64, json, pathlib, sys
image = json.load(sys.stdin)["screenshot"]
if not image["success"]:
    sys.exit(image.get("message") or "Screenshot unavailable")
pathlib.Path("page.png").write_bytes(base64.b64decode(image["data"].split(",", 1)[1]))
'
```

## FAQ

### How do I scrape a JavaScript-rendered page?

The web scraping API renders the page in a browser. If the first response contains a loading state, [wait for a specific element](https://docs.context.dev/scrape/waiting-for-content). For example, add `"sharedParams": { "waitFor": "article h1" }` to the request body to wait for a heading inside an article. Pick a selector that appears when your content is ready.

### How do I remove menus and cookie banners?

Start with `mainContentOnly` for articles. If you need a particular section, use [content filters](https://docs.context.dev/scrape/content-filtering) such as `"includeSelectors": ["article"]` and `"excludeSelectors": ["article aside"]` inside `sharedParams`. For overlays in screenshots, use the [cookie banner and popup options](https://docs.context.dev/scrape/cookie-banners-and-popups).

### Why did I get HTTP 200 with a missing output?

Each requested format has its own `success` flag. A screenshot can fail while Markdown succeeds. Save the successful data, inspect `error_code` and `message` on the failed output, and keep `request_id` for [troubleshooting](https://docs.context.dev/scrape/timeouts-and-errors#failed-outputs). A `null` success flag means the format was skipped.

### How do I scrape multiple URLs?

| Starting point | Use |
| --- | --- |
| One known page | [Scrape](https://docs.context.dev/scrape/overview) for one or more formats |
| A list of known URLs | [Batch](https://docs.context.dev/batches/overview) to process the list asynchronously |
| A site where you need to discover pages first | [Map](https://docs.context.dev/map/overview) to list URLs, or [Crawl](https://docs.context.dev/crawl/overview) to fetch linked pages |

Use these examples on pages you have permission to access. Respect site terms and rate limits.
