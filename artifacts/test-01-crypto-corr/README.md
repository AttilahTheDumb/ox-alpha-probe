# Test 1 Artifact: Live Crypto Correlation Heatmap

## Files

- `index.html` — The 17,023-byte standalone HTML file (see your local copy at `/Users/user/crypto-corr/index.html`)
- `screenshot-live.png` — Heatmap rendering with tooltip visible
- `screenshot-error-state.png` — Error state after API domain blocked

## How to Run

```bash
# Open the file directly in a browser
open index.html

# Or serve locally
python -m http.server 8000
# Then visit http://localhost:8000/index.html
```

## What It Does

1. Fetches 25 hourly klines per symbol from Binance public REST (`data-api.binance.vision`, fallback `api.binance.com`)
2. Drops the in-progress candle → 24 completed hourly closes
3. Validates shape, timestamps, and hourly spacing
4. Computes Pearson correlation matrix in vanilla JS
5. Renders interactive RdBu heatmap with hover/focus tooltips
6. Toggle between price-level and log-return correlation
7. Refresh button re-fetches without page reload
8. Clear error state on API failure — no silent fail, no fake data

## Verification Notes

- **Correlation math:** Verified against NumPy `np.corrcoef` on identical closes → max deviation 2.2×10⁻¹⁶ (machine epsilon)
- **Error state:** Verified via CDP `Network.setBlockedURLs` blocking both Binance domains → error banner + stale badge triggered correctly
- **File size:** 17,023 bytes (sha256: 313b2580230d1c15)
