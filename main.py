#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry program.

Writes a single pitch line (<=199 chars) to /output/entry.txt.
"""

import os

LINE = "Free ice is under your feet, so I'm not selling ice. I'm selling the only block with a certificate, a serial number, and five emperors already bidding double for it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
