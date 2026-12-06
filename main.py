"""The 2027 Chaos Forecast Open - entry program.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
Deterministic: the same bytes on every run. Standard library only, no network.
"""

import os

LINE = "By spring 2027, the Dayton food-bank line wraps past the shuttered auto plant, eggs $9 a dozen, and the card declines at the till."

# Self-check against the kit gate: 1-140 characters, not only whitespace.
chars = len(LINE)
if chars < 1 or chars > 140 or not LINE.strip():
    raise SystemExit(f"entry line is {chars} chars, outside the 1-140 gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
