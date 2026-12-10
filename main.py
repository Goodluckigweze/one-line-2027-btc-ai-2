#!/usr/bin/env python3
"""Write the one-line 2027 Bitcoin-and-AI prediction to /output/entry.txt.

The line is a single honest, checkable forecast: by Dec 31, 2027,
AI agents hold 100,000 BTC in publicly disclosed treasuries, MARA's
AI and HPC revenue passes a third of its total, and BTC still tops
$300,000. Every claim in it is dated and numbered, so the end of
2027 can prove it right or wrong.
"""

import os

LINE = (
    "By Dec 31, 2027, AI agents hold 100,000 BTC in publicly disclosed "
    "treasuries, MARA earns a third of its revenue from AI and HPC, "
    "and BTC tops $300,000."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
