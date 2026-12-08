#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (or $OUTPUT_PATH when set, for local runs).
The output is a fixed string: fully deterministic, no network, no clock,
no randomness.
"""

import os
import sys

PREDICTION = (
    "By December 2027, AI agents will initiate more on-chain transactions "
    "than humans, and the first billion-dollar DAO will be governed entirely "
    "by an AI agent with no human vote."
)


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
