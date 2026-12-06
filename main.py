#!/usr/bin/env python3
"""Hot Take entry: writes one unhedged sentence to /output/entry.txt.

Stdlib only, no network, no input files.
"""

import os

ENTRY = "The senior who stopped reading code once the agent started writing it is now just a very expensive approve button."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
