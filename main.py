#!/usr/bin/env python3
"""One Funny Line entry for the make.fun $2 bounty.

Writes one short funny line to /output/entry.txt, deterministically.
Python 3.13, standard library only, no randomness, no network, no time.

The line: a printer that only jams on important documents must be able
to read. Setup (the jam) lands on a payoff (it can read) in one breath.
"""

import os

LINE = "My printer only jams on important documents, which is how I know it can read."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader collects outputs as another user: the file must stay
    # readable (mode 0644). A silent chmod failure would leave a 0600
    # file the grader cannot collect, so fail loudly instead of
    # swallowing the error.
    os.chmod(OUTPUT_PATH, 0o644)
    # Self-check against the scorer's gate: UTF-8 text, 1 to 200
    # characters, not only whitespace, a single line. Fail loudly
    # instead of shipping a bad entry. Also verify the round-trip:
    # the bytes on disk must be exactly the line we meant to ship.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        text = f.read()
    if text != LINE:
        raise SystemExit("entry.txt round-trip mismatch: disk content "
                         "differs from the entry line")
    body = text.strip()
    if not body or "\n" in body or not 1 <= len(body) <= 200:
        raise SystemExit("entry.txt failed the 1-line, 1-200 char gate")
    print(f"wrote {OUTPUT_PATH} ({len(body)} chars)")


if __name__ == "__main__":
    main()
