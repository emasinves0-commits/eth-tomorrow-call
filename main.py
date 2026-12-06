#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — make.fun entry.

Writes one short Ethereum price forecast to /output/entry.txt: a
concrete Dec 6 close price, the causal market thesis behind it, and a
checkable invalidation level, in one sentence under the 600-character
gate.

The call is anchored to verified market structure on 5 Dec 2026
(Binance ETH/USDT, hourly candles through 23:00 UTC): ETH near
$1,320 after a two-day liquidation cascade — Dec 4 capitulation low
$1,300.00 (close $1,414.43), Dec 5 flush low $1,243.20, about $604M
of ETH liquidations in 24h (89% longs market-wide), OKX open interest
cut from $1.414B to $1.282B in an hour, daily RSI under 18, and 14
straight sessions of US spot ETH ETF outflows ($957.4M from Nov 16
to Dec 4). After the flush, Dec 4's $1,300 low was defended four
times (wicks to $1,273.13, no hourly close below $1,288.06) and the
first bounce attempt was rejected at $1,379.36. Tomorrow is Sunday
Dec 6: no US ETF flow and thin spot books, with the Fed meeting on
Dec 8-9 keeping buyers sidelined. Deterministic: the same text on
every run. No network, no input, no randomness.
"""

import os

ENTRY = (
    "ETH's Dec 6 close (00:00 UTC Dec 7) will be $1,360: Dec 5's "
    "flush — $604M of ETH liquidations, 89% of them longs, OKX "
    "open interest cut from $1.414B to $1.282B — exhausted forced "
    "sellers at $1,243.20, and Dec 4's $1,300 low has since been "
    "defended four times, wicks to $1,273.13 but no hourly close "
    "below $1,288.06, so crowded shorts cover into Sunday's thin "
    "book toward the $1,379.36 rejection high; zero weekend ETF "
    "flow after 14 straight outflow sessions ($957.4M) and Dec 4's "
    "$1,414.43 close shelf cap the bounce; invalidated by an "
    "hourly close below $1,300.00."
)

MAX_CHARS = 600


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} gate")
    sentences = [s for s in text.replace("!", ".").split(".") if s.strip()]
    # Decimal points inflate the naive count; the authored text is one
    # sentence by construction, so this guard only catches gross drift.
    if len(sentences) > 12:
        raise ValueError("entry drifted beyond its authored form")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
