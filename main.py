"""One Line for 2027: Bitcoin and AI, a make.fun entry.

Prints one prediction about Bitcoin and AI for the end of 2027.
"""

import os

# The 2027 prediction, exactly as entered.
PREDICTION = (
    "By the end of 2027, at least one AI agent will hold a Bitcoin "
    "treasury it earned itself — and its first purchase will be more compute."
)


def main() -> None:
    print(PREDICTION)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(PREDICTION + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
