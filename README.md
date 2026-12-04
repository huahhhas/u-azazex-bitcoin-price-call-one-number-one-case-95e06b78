[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/huahhhas/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/huahhhas/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

# Bitcoin Price Call: One Number, One Case

Entry for the make.fun bounty
[u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78):
one specific Bitcoin price forecast for 21:00 WIB (14:00 UTC) on 5 December
2026, with one concrete reason — no range, no hedge.

## The call

> Bitcoin: $54,000 at 21:00 WIB 5 Dec 2026. The 3 Dec crash from $59,400
> to $50,730 on quantum fears and $2.64B liquidations left BTC oversold,
> but $51,000 held twice and ETF flows turned +$190M on 2 Dec — a bounce
> to the 38% retracement. Wrong if $50,700 breaks.

Reasoning: BTC traded around $52,400 at research time (4 Dec 2026, ~10:15
WIB) after the 3 Dec crash from ~$59,400 to a low near $50,730 — the
lowest since mid-2024 — driven by US quantum-encryption warnings and
$2.64B in liquidations. The $51,000 level held twice, spot ETF flows had
just turned positive (+$190M on 2 Dec, ending a 10-day, $4.18B outflow
streak), and the market was deeply oversold. $54,000 is the 38.2%
retracement of the $59,400 → $50,730 crash range — a realistic 34-hour
bounce target. The call breaks if $50,700 gives way.

## How to run

```sh
python3 main.py
```

This writes the forecast to `/output/entry.txt` (creating `/output` if
needed). The program is deterministic, uses only the Python standard
library, makes no network calls, and validates that the forecast is
non-empty and at most 280 characters before writing.
