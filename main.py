"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one two-sentence ETH call to /output/entry.txt: a committed
direction (down), one checkable catalyst (the Fed's Dec 9 rate decision
plus spot Ether ETF outflows), and one exact invalidation level
(a close above $1,518.35, the Dec 7 daily high).

Facts checked at build time (2026-12-09, ~00:20 UTC): ETH traded near
$1,432.96, the Dec 7 daily high was $1,518.35, U.S. spot Ether ETFs had
recorded 15 straight net-outflow sessions through Dec 7, and the Federal
Reserve rate decision falls on Dec 9.
"""

import os

ENTRY_TEXT = (
    "ETH falls tomorrow: the Fed's Dec 9 rate decision keeps real yields "
    "high while spot Ether ETFs bleed again after 15 straight outflow "
    "sessions through Dec 7. A close above $1,518.35 proves me wrong."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate(text):
    """Hold the call to the gate and to its own shape.

    The gate wants 1-240 chars of non-whitespace text; the brief wants
    a direction, a catalyst, and one exact invalidation price, so the
    check also pins the invalidation level the call commits to.
    """
    if not text.strip():
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    if "$1,518.35" not in text:
        raise ValueError("entry text lost its exact invalidation level")


def main():
    validate(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
