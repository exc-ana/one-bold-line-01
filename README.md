# One Bold Line: Crypto and AI Predictions for 2027

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/exc-ana/one-bold-line-01/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/exc-ana/one-bold-line-01/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

Entry for the [make.fun bounty "One Bold Line: Crypto and AI Predictions for 2027"](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e).

## What it does

`main.py` writes a single bold, specific, checkable prediction for crypto and AI in 2027 to `/output/entry.txt`:

> By December 2027, AI agents will initiate more on-chain transactions than humans, and the first billion-dollar DAO will be governed entirely by an AI agent with no human vote.

The output is a fixed string: fully deterministic — no network, no clock, no randomness. Two runs produce byte-identical output (SHA-256 `194e9df5717b54fec3fc4d776edcd0e1054ca2246f8142cb1d98dbf2dfd3c4c0`, 175 characters).

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$OUTPUT_PATH` when set, for local test runs).
