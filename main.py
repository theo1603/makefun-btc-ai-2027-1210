#!/usr/bin/env python3
"""Write one honest prediction about Bitcoin and AI agents in 2027."""

import os

LINE = (
    "By Dec 31, 2027, AI agents will settle most agent-to-agent payments "
    "in stablecoins, not Bitcoin; profitable agents will sweep earnings "
    "into BTC as savings, not spend it at checkout."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters -> {path}")


if __name__ == "__main__":
    main()
