"""Write one original programmer one-liner to /output/entry.txt.

Stdlib only. No network, no clock, no randomness: the joke is fixed text.
"""

import os

# The joke is built from its two beats: the setup (code worked first try)
# and the punchline (a day lost to the mystery). Keeping them separate
# makes the reversal visible in the code instead of hiding it in one literal.
SETUP = "My code worked on the first try"
PUNCHLINE = "so I spent the rest of the day figuring out what I broke."

JOKE = SETUP + ", " + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
