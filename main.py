"""One Line for 2027: Bitcoin and AI.

Prediction: 55%: By 31 Dec 2027, AI agents will curtail at least 100 MW of Texas Bitcoin mining load in a single ERCOT event, with no per-event human approval, and the miner will report it.
"""

import os

LINE = (
    "55%: By 31 Dec 2027, AI agents will curtail at least 100 MW of Texas "
    "Bitcoin mining load in a single ERCOT event, with no per-event human "
    "approval, and the miner will report it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
