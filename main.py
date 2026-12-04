#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

Deterministic: stdlib only, no network, no randomness, no clock.
The forecast is a fixed string written by this program.
"""

import os

FORECAST = (
    "BTC $53,900 at 21:00 WIB 5 Dec 2026. After the NSA quantum-warning "
    "crash to $50,730, RSI 17.4 is extremely oversold and the $50k wall "
    "held, with 85,000 BTC accumulated in 30 days, so the relief bounce "
    "consolidates above $52k. Wrong if a daily close breaks $49,500."
)


def main():
    text = FORECAST
    assert text.strip(), "forecast must not be empty"
    assert len(text) <= 280, f"forecast is {len(text)} chars, over 280"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
