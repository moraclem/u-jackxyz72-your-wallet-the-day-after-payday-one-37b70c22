"""Your Wallet the Day After Payday: One Honest Line.

Writes the wallet's one honest line to /output/entry.txt.
Pure standard library, deterministic, no inputs.
"""

import os

LINE = (
    "At 9 a.m. I was fat with your paycheck; by lunch you'd spent me "
    "on $412 'investment' shoes \u2014 now they have more cushioning than I do."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Gate guard: the entry must be 1-200 characters, never blank.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry line out of gate range: {len(LINE)} chars")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
