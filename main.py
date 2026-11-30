"""Write one original programmer one-liner to /output/entry.txt.

Stdlib only. No network, no clock, no randomness: the joke is fixed text.
"""

import os

JOKE = "My code worked on the first try, so I spent the rest of the day figuring out what I broke."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
