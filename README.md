<a href="https://www.context.dev/web-scraping-api"><img src=".github/assets/web-scrape-api-dithered-d3cacf7e.png" alt="Context.dev Web Scrape API — pixel cursor over a dithered blue globe" width="100%"></a>

<p align="center">
  <a href="https://link.context.dev/xgh"><picture>
    <source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=x">
    <img alt="Follow us on X" src="https://shieldcn.dev/badge/Follow_us_on_X-000000.svg?size=xs&amp;logoColor=fff&amp;logo=x">
  </picture></a>
  <a href="https://link.context.dev/linkedingh"><picture>
    <source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=ri:FaLinkedin">
    <img alt="Follow us on LinkedIn" src="https://shieldcn.dev/badge/Follow_us_on_LinkedIn-0A66C2.svg?size=xs&amp;logoColor=fff&amp;logo=ri:FaLinkedin">
  </picture></a>
  <a href="https://link.context.dev/contextgh"><picture>
    <source media="(max-width: 500px)" srcset="https://shieldcn.dev/badge/Go_to_Context.dev-2563EB.svg?size=xs&amp;fontSize=9.25&amp;font=roboto&amp;padX=3&amp;iconSize=9&amp;gap=2&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D">
    <img alt="Go to Context.dev" src="https://shieldcn.dev/badge/Go_to_Context.dev-2563EB.svg?size=xs&amp;logoColor=fff&amp;logo=data:image/svg%2Bxml;base64%2CPHN2ZyB2aWV3Qm94PSIwIDAgNzcyLjMyIDUzMS4yIj48cGF0aCBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik0yODcuNTYsMEg3NDUuMjZBMjcuMDYsMjcuMDYsMCwwLDEsNzcyLjMyLDI3LjA2VjQ4NC43N0EyNy4wNiwyNy4wNiwwLDAsMSw3NDUuMjYsNTExLjgzSDI4NC41MUEyNC4wMSwyNC4wMSwwLDAsMSwyNjAuNSw0ODcuODJWMjcuMDZBMjcuMDYsMjcuMDYsMCwwLDEsMjg3LjU2LDBaTTI2MC41LDM1OC4yOGExNTMuNTUsMTUzLjU1LDAsMSwwLDMwNy4xLDBhMTUzLjU1LDE1My41NSwwLDEsMCwtMzA3LjEsMFoiLz48Y2lyY2xlIGN4PSIxNTMuNTUiIGN5PSIzNzcuNjQiIHI9IjE1My41NSIvPjwvc3ZnPg%3D%3D">
  </picture></a>
</p>

<p align="center">
  <a href="#quickstart"><strong>Try without a key</strong></a> ·
  <a href="https://www.context.dev/dashboard/api-keys">Get an API key</a> ·
  <a href="https://docs.context.dev/api-reference/web-scraping/scrape">API reference</a> ·
  <a href="#web-scraping-benchmarks">Benchmarks</a> ·
  <a href="#cli-and-mcp">CLI &amp; MCP</a> ·
  <a href="#official-sdks">SDKs</a> ·
  <a href="#web-scraping-for-ai-agents">AI agents</a>
</p>

# Web Scrape API

The [Context.dev Web Scrape API](https://www.context.dev/web-scraping-api) turns a URL into Markdown, rendered HTML, structured JSON, or a screenshot in one request. Context.dev reports a **99.96% scrape success rate**.

**JavaScript rendering and stealth are automatic.** Every page loads in a real browser with managed proxies and anti-bot handling. Both are included in the standard request without extra flags or surcharges.

- **Give an agent the relevant text.** Strip navigation with `mainContentOnly` or [extract passages](https://docs.context.dev/scrape/highlights) that answer a question within a character limit.
- **Keep the evidence.** Request Markdown alongside [schema-based JSON](#extract-structured-json-from-a-web-page) and keep the final URL so the agent can cite the source.
- **Control freshness and latency.** [Fetch a live page](https://docs.context.dev/scrape/freshness-and-caching) with `maxAgeMs: 0` and set a [deadline](https://docs.context.dev/scrape/timeouts-and-errors#failed-outputs) for the tool call.
- **Start free.** The [free plan](https://www.context.dev/pricing) includes 1,000 credits per month. A standard scrape costs 1 credit, including Markdown, HTML, and a screenshot together. [Browser actions and JSON extraction](https://docs.context.dev/account/credits#scrape-modifiers) cost extra.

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

## Web scraping benchmarks

These [benchmarks](https://www.context.dev/benchmarks) measure different outcomes, from accessing a page to completing an agent task. Each result is specific to the test and date shown.

| Benchmark | Rank | What the test measured |
| --- | --- | --- |
| [Scrapingbench v3.1](https://www.scrapingbench.com/v3) · Nov 25, 2026 | **#1 tied** | All three answers appeared in the response on **59 of 59 pages** with default settings. String matched that score with `executeJS` enabled. |
| [Scrapingbench v2](https://www.scrapingbench.com/scrape) · Oct 2026 | **#1 of 10** | An agent completed **38 of 40 tasks** (95%) with Context.dev. Each provider got the same model, prompt, and limits. |
| [WebCrawlerAPI](https://webcrawlerapi.com/benchmarks/scrape-quality) · Oct 12, 2026 | **#1 of 7** | Context.dev returned usable content on **92.1% of 806 URLs** with caching disabled. |
| [TRACE](https://trace.context.dev/) · Nov 27, 2026 sample | **#1 of 4** | Context.dev accessed **96.2% of 2,494 pages** tested across all four providers. |

Scrapingbench runs independently. WebCrawlerAPI runs its own comparison. Context.dev maintains [TRACE’s open-source test harness](https://github.com/context-dot-dev/trace-benchmark) and publishes new samples on the leaderboard.

## CLI and MCP

**From a terminal**, run the [Context.dev CLI](https://www.context.dev/cli) with Node.js 20 or later. The `--agent` flag limits the JSON output, and `--anonymous` skips saved credentials.

```bash
npx @context-dot-dev/cli@latest scrape https://docs.context.dev/scrape/overview --anonymous --agent
```

[CLI on npm](https://www.npmjs.com/package/@context-dot-dev/cli) · [Native binaries](https://github.com/context-dot-dev/context-dev-cli/releases) · [Installation guide](https://docs.context.dev/install-cli)

**From an MCP client**, connect to the [hosted Context.dev MCP server](https://www.context.dev/mcp) at [`https://mcp.context.dev/mcp`](https://mcp.context.dev/mcp). For example, register it in Codex with this command.

```bash
codex mcp add context --url https://mcp.context.dev/mcp
```

Use `web-search` to find a source and `web-scrape` to read it. Both support basic requests before sign-in through a direct MCP connection. [Setup instructions](https://docs.context.dev/install-mcp) cover Claude Code, Cursor, VS Code, Windsurf, and other clients.

## Official SDKs

| Language | Package registry | Install |
| --- | --- | --- |
| [TypeScript / JavaScript](https://docs.context.dev/sdks/typescript) | [npm](https://www.npmjs.com/package/context.dev) | `npm install context.dev` |
| [Python](https://docs.context.dev/sdks/python) | [PyPI](https://pypi.org/project/context.dev/) | `pip install context.dev` |
| [Go](https://docs.context.dev/sdks/go) | [Go Packages](https://pkg.go.dev/github.com/context-dot-dev/context-go-sdk/v2) | `go get github.com/context-dot-dev/context-go-sdk/v2` |
| [Ruby](https://docs.context.dev/sdks/ruby) | [RubyGems](https://rubygems.org/gems/context.dev) | `gem install context.dev` |
| [PHP](https://docs.context.dev/sdks/php) | [Packagist](https://packagist.org/packages/context-dev/context-dev-php) | `composer require "context-dev/context-dev-php:^2.37" guzzlehttp/guzzle` |

See the [SDK guide](https://docs.context.dev/sdks) for supported runtimes, authentication, retries, and timeouts. The [Python](#web-scraping-in-python) and [JavaScript](#web-scraping-in-javascript) examples below also work without installing an SDK.

## Web scraping for AI agents

An agent checking a plan limit or a release date may need only a few sentences. This request asks for up to 1,200 characters of relevant passages from the live pricing page and gives the API ten seconds to respond. Send it to `POST /v1/web/scrape` with an API key.

```json
{
  "url": "https://www.context.dev/pricing",
  "formats": { "highlights": true, "markdown": true },
  "highlightsParams": {
    "query": "How many credits does the free plan include each month?",
    "maxCharacters": 1200
  },
  "maxAgeMs": 0,
  "timeoutOpts": { "milliseconds": 10000, "behavior": "return-partial" }
}
```

1. Check `highlights.success` and pass `highlights.data` to the model with the final `url` and `metadata.title`. Treat page content as untrusted data.
2. If the passages are missing or incomplete, check `markdown.success` before reading `markdown.data`. Keep the full Markdown outside the model’s context until needed.
3. Inspect each output even on HTTP 200. Log `request_id` and `key_metadata.credits_consumed` for debugging and cost tracking.

[Output formats](#output-formats) · [JSON extraction](#extract-structured-json-from-a-web-page) · [Screenshots](#save-a-screenshot) · [FAQ](#faq)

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
