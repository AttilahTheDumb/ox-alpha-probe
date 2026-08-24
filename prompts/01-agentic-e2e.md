# Test 1: Agentic End-to-End

**Task:** Build a standalone HTML page that visualises real-time cryptocurrency price correlations.

## Requirements

1. Fetch live data from a free public API (no API key required).
2. Calculate the Pearson correlation matrix across BTC, ETH, and SOL over the last 24 hours of hourly closes.
3. Render an interactive heatmap using only vanilla JS (no external charting libraries).
4. The page must work when opened as a local `file://` — no bundler, no build step.
5. Include a 'Refresh' button that re-fetches and re-calculates without reload.
6. If any API is down or returns malformed data, the page must display a clear error state — do not silently fail or fake data.

## Verification

Build the file, save it, open it in a browser, screenshot the result, and report:
- (a) whether the correlation values match manual calculation on a sample
- (b) whether the error state triggers correctly when you block the API domain in devtools
- (c) the exact file size in bytes
