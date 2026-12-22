"""The worst menu description, in one line.

The bounty asks for one line of at most 180 characters: a menu description so bad it is
funny. The line is the program's only output, chosen by a stable hash of an optional seed so
the same seed always gives the same line, with no clock and no randomness.
"""
import hashlib
import os
import sys

LINES = [
    "Our soup: it is warm, and there is a lot of it. Please do not ask what is in it, the chef cried once already.",
    "Salad, technically. Leaves were involved. Some of them were green. Price is a number we chose with feeling.",
    "The burger: beef, bun, and an apology you will hear later. Served with fries that have seen things.",
    "Dessert of the day: it is the day's dessert. We do not know which day. It tastes like the answer is Tuesday.",
    "Pasta, in the style of our kitchen: the water boiled, the sauce arrived, and a decision was made.",
]

DEFAULT_SEED = "menu"


def line_for(seed: str) -> str:
    """One line for a seed: the same seed always gives the same line."""
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    return LINES[digest[0] % len(LINES)]


def main() -> None:
    seed = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SEED
    dst = os.environ.get("OUTPUT_DIR")
    text = line_for(seed)[:180]
    if dst:
        with open(os.path.join(dst, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
    else:
        print(text)


if __name__ == "__main__":
    main()
