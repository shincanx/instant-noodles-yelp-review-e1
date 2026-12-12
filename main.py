"""I Was Dinner, Not a Wingman.

One-line Yelp review from a packet of instant noodles, written to
$MAKEFUN_OUTPUT_DIR/entry.txt for the make.fun bounty.
"""

import os

REVIEW = (
    "One star. At 2:22 he told me about his ex while I softened, "
    "then texted her 'u up?' with my steam still on his glasses. "
    "I was dinner, not a wingman."
)


def main() -> None:
    output_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
