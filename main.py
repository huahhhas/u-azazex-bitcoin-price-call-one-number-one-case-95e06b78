"""Bitcoin Price Call: One Number, One Case.

Writes a single deterministic Bitcoin price forecast to /output/entry.txt.

The forecast is a fixed constant: no network access, no randomness, no
clock reads at grading time, so repeated runs produce byte-identical output.
Only the Python standard library is used.
"""

import os

FORECAST = (
    "Bitcoin: $54,000 at 21:00 WIB 5 Dec 2026. "
    "The 3 Dec crash from $59,400 to $50,730 on quantum fears and $2.64B "
    "liquidations left BTC oversold, but $51,000 held twice and ETF flows "
    "turned +$190M on 2 Dec \u2014 a bounce to the 38% retracement. "
    "Wrong if $50,700 breaks."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not FORECAST.strip():
        raise ValueError("forecast must not be blank")
    if len(FORECAST) > MAX_CHARS:
        raise ValueError(
            "forecast is %d characters, over the %d limit"
            % (len(FORECAST), MAX_CHARS)
        )
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORECAST + "\n")


if __name__ == "__main__":
    main()
