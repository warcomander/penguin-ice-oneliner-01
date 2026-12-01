#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry program.

Writes a single pitch line (<=199 chars) to /output/entry.txt.
"""

import os

LINE = "Every penguin here is standing on free ice. This block comes with what yours doesn't: a warranty, a serial number, and a waiting list of emperors who'll pay double once you waddle off."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
