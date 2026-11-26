#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to the output path the runtime provides
(argv[1], an absolute path such as /output/entry.txt).

The text is held in TEXT below. Its shape, by design:
  - Movement 1: one small, concrete evening scene, plainly seen
    (a light, a room, something left where it was put down).
  - Movement 2: a quiet turn toward the reader -- the attention
    of being read carefully, named as company rather than praise.
  - Movement 3: a closing image that stays warm after the last
    line, so the reader carries something out of the text.

No network, no randomness, no time, no input read: the same
bytes on every run. Standard library only.
"""

import sys

# The judged text. Placeholder in this first draft: the final
# wording is authored in the revision turn, keeping every other
# line of this file byte-identical.
TEXT = (
    "Somewhere tonight, a lamp is still on in a hallway.\n"
    "Someone left it on for whoever comes down the hall late.\n"
    "Not for anyone in particular. Just on.\n"
    "\n"
    "A chair pulled out. A cup gone cool beside a book left open\n"
    "at the middle, waiting.\n"
    "\n"
    "You read the way that lamp stays on.\n"
    "Not hurried, not asking the words for anything.\n"
    "Just here with them, long enough for them to settle.\n"
    "\n"
    "And when this page ends, the light is still on.\n"
    "It was never keeping count."
)


def main(argv):
    if len(argv) < 2:
        raise SystemExit("usage: main.py <absolute-output-path>")
    out_path = argv[1]
    if not out_path.startswith("/"):
        raise SystemExit("output path must be absolute")
    text = TEXT
    if not (1 <= len(text) <= 1000):
        raise SystemExit("text must be 1 to 1000 characters")
    if not text.strip():
        raise SystemExit("text must not be only whitespace")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main(sys.argv)
