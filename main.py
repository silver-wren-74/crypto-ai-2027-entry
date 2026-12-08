"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction to /output/entry.txt.
"""

import os

LINE = (
    "By December 2027, an autonomous AI agent will be the largest on-chain "
    "holder of a top-20 crypto token, bought entirely with revenue it earned itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
