#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line -- a single predicted lowest SOL price in USD for the
next 24 hours, plus a short reason why -- to /output/entry.txt.
"""
import os

ENTRY = "Low $57.85 \u2014 SOL cracks the $58 shelf after today's 2% slide and flushes before Asia wakes up."

def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
