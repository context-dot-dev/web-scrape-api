// Run with Node.js 18+ and an optional public URL. Redirect stdout to save the JSON.
const url = process.argv[2] ?? "https://docs.context.dev/scrape/overview";
const key = process.env.CONTEXT_DEV_API_KEY;

async function scrape(url) {
  const response = await fetch("https://api.context.dev/v1/web/scrape", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...(key && { Authorization: `Bearer ${key}` }),
    },
    body: JSON.stringify({ url, formats: { markdown: true, html: true } }),
    signal: AbortSignal.timeout(60_000),
  });
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${await response.text()}`);

  const page = await response.json();
  const result = { url: page.url, title: page.metadata?.title };
  for (const format of ["markdown", "html"]) {
    const output = page[format];
    if (output.success) {
      result[format] = output.data;
    } else {
      console.error(`${format}: ${output.message ?? output.error_code ?? "unavailable"}`);
      process.exitCode = 1;
    }
  }
  return result;
}

try {
  console.log(JSON.stringify(await scrape(url), null, 2));
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
