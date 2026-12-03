#!/usr/bin/env python3
"""One-line office joke entry for make.fun bounty
u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.

Writes the entry joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

JOKE = (
    "The open-plan office taught me my colleague's lunch order, "
    "her boyfriend's name and her therapist's advice, but not her job."
)


def main() -> int:
    joke = JOKE

    # Gate validation: UTF-8, 1-200 chars, one line, not only whitespace.
    joke.encode("utf-8")
    if not 1 <= len(joke) <= 200:
        raise ValueError(f"joke length {len(joke)} outside 1-200 chars")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if not joke.strip():
        raise ValueError("joke must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(joke)

    # Round-trip check: what landed on disk must be exactly the joke.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != joke:
        raise ValueError("round-trip mismatch: entry.txt differs from joke")
    if len(written) != 124:
        # Verified length of the entry joke (counted with Python len()).
        raise ValueError(f"expected 124 characters, got {len(written)}")

    print(f"Wrote {len(joke)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
