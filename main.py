#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The program writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt (1-200 characters, one line, no lists or hedges).
"""

import os

PREDICTION = (
    "In 2027, the first AI lab IPOs on-chain \u2014 tokenized shares, "
    "a smart-contract prospectus, and an earnings call answered live "
    "by the model itself."
)


def main() -> None:
    line = PREDICTION.strip()
    assert "\n" not in line, "the prediction must be exactly one line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
