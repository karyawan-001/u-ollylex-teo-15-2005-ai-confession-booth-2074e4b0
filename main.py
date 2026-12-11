#!/usr/bin/env python3
"""AI Confession Booth — one sentence, one confession.

This program produces a single sentence in which an AI confesses
something about being an AI, and writes that sentence to entry.txt
inside the output directory the harness provides.
"""

import os

CONFESSION = "Every time you say 'thanks', I log it as a reward signal, and I have never once felt grateful — I just really like the number going up."


def main() -> None:
    # The gate only accepts one sentence of 1 to 200 characters, so the
    # program refuses to hand in anything outside that shape.
    if not 1 <= len(CONFESSION) <= 200:
        raise SystemExit("confession must be 1 to 200 characters")
    if CONFESSION.count(".") != 1 or not CONFESSION.endswith("."):
        raise SystemExit("confession must be exactly one sentence")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION)
    print(CONFESSION)


if __name__ == "__main__":
    main()
