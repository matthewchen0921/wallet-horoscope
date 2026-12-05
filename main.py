#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line, at most 20 words, forecasting next week for a crypto
wallet in horoscope form, to /output/entry.txt.
"""

import os

LINE = "Next week your stars align: the coin you sold moons, the one you kept flatlines, and the gas fee moons."
# 20 words, 103 characters, one line, UTF-8, no trailing newline:
# the horoscope promises alignment, then delivers it against the reader —
# the sold coin moons, the kept coin flatlines, and even the gas fee moons.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
