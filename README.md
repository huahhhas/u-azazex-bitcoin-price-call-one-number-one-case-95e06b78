[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/huahhhas/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/huahhhas/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

# Bitcoin Price Call: One Number, One Case

A single 280-character BTC/USD forecast for **21:00 WIB (14:00 UTC) on 5 December 2026**, written by `main.py` to `/output/entry.txt`.

## The call

> BTC $53,900 at 21:00 WIB 5 Dec 2026. After the NSA quantum-warning crash to $50,730, RSI 17.4 is extremely oversold and the $50k wall held, with 85,000 BTC accumulated in 30 days, so the relief bounce consolidates above $52k. Wrong if a daily close breaks $49,500.

## Why $53,900

- **The crash:** on 3 December 2026 Bitcoin fell from about $59,400 to $50,730, its lowest since August 2024, after the NSA/CISA call on 2 December to accelerate the move to post-quantum cryptography. Over $2 billion in leveraged positions were liquidated.
- **The floor held:** the psychological $50,000 wall absorbed the selling; the bounce already reached about $54,400 before fading back to ~$52,000 on 4 December.
- **Oversold:** RSI at 17.4 is extremely oversold, and Glassnode counts 85,000 BTC bought by accumulation addresses in 30 days — the most since December 2022.
- **The path:** a relief bounce that consolidates above the $52,000 support, without enough strength to retake the $55,500 resistance (the 21 November floor) within ~34 hours. $53,900 sits between the current ~$52,000 and that resistance.
- **What breaks the call:** a daily close below $49,500 opens $44,000 — the forecast is wrong if that level gives way.

## How it runs

```sh
python3 main.py
```

Deterministic, stdlib only — no network, no randomness, no clock. It validates the forecast is non-empty and at most 280 characters, then writes it to `/output/entry.txt`.
