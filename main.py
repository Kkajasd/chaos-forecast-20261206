"""Entry for the chaos-forecast bounty.

Writes a single 130-character line describing a spring-2027 grocery
crisis to /output/entry.txt. Pure stdlib, no network, no clock,
fully deterministic.
"""

import os

# Named parts of the entry line.
SCENE = "By spring 2027, the Dayton food-bank line wraps past the shuttered auto plant"
PRICE = "eggs $9 a dozen"
CARD = "the card declines at the till"

ENTRY = ", ".join([SCENE, PRICE, "and " + CARD]) + "."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
