#!/usr/bin/env python3
"""Write the load-bearing excuse entry to output/entry.txt"""
import os
import sys

ENTRY = "I hardcoded Client 7's broken date format (2026-02-30 → 2026-02-28) as a temp fix — now 12,847 invoice rows/month depend on it, revert breaks month-end close\n"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {output_path}")

if __name__ == "__main__":
    main()