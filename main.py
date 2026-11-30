#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes the funniest one-line hotel review a cat would leave for its
human to /output/entry.txt. Deterministic, standard library only: the
review is a single fixed line, so every run produces byte-identical
output.
"""

import os

REVIEW = (
    "Five stars: the bed is a sunbeam with a heartbeat, "
    "room service opens tins on command, "
    "and the staff apologises every time I bite them."
)

MAX_CHARS = 159


def main() -> None:
    text = REVIEW.strip()
    if not text:
        raise SystemExit("review is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "review is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read the file back and verify it holds exactly the review: a
    # truncated or re-encoded write must fail loudly, not ship silently.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("verification failed: entry.txt does not match the review")
    print("wrote %d characters to %s" % (len(text), path))
    print(text)


if __name__ == "__main__":
    main()
