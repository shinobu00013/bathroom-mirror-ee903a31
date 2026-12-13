"""One sticky note, left where the sleepyhead cannot miss it.

The joke treats the glass as a grumpy witness, then flips its grumble
into proof of affection, so the teasing lands as tenderness instead.
A pre-caffeine zombie is specific enough to picture, yet kind enough
that finding this at dawn would feel like being adored, not mocked.
"""

import os

NOTE = (
    "Morning, my favorite zombie \u2014 the mirror complained you keep "
    "staring, so I told it that's just what love looks like before coffee."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)
    print(NOTE)


if __name__ == "__main__":
    main()
