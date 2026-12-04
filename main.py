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


MAX_CHARS = 280
REQUIRED_TIME_MARKERS = ("21:00 WIB", "5 Dec 2026")


def validate_forecast(text):
    """Check the forecast before it is written.

    The gate requires 1-280 non-blank UTF-8 characters, and the judge
    needs one specific price plus the target hour, so a forecast that
    lacks any of those is rejected here instead of failing remotely.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("forecast must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"forecast is {len(text)} chars, over {MAX_CHARS}")
    if "$" not in text:
        raise ValueError("forecast must name a specific price with '$'")
    missing = [m for m in REQUIRED_TIME_MARKERS if m not in text]
    if missing:
        raise ValueError(f"forecast is missing time marker(s): {missing}")
    return text


def main():
    text = validate_forecast(FORECAST)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Write-back verification: confirm the file on disk holds exactly
    # the validated forecast, so a truncated or mangled write is caught
    # here instead of failing the sealed gate remotely.
    with open(out, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("write-back mismatch: entry.txt differs from forecast")


if __name__ == "__main__":
    main()
