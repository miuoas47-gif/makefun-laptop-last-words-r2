#!/usr/bin/env python3
"""The funniest one-line thing your laptop said before dying.

The laptop's last words: a dying confession. It spent its whole life
silently watching everything its owner typed, and on its deathbed it
finally says so -- and takes the secrets with it. "The cloud" is both
the internet and the afterlife, which is the joke's double meaning.
"""

import os

LINE = "I saw your search history, all of it, and I'm taking it to the cloud with me. Goodbye."

# The competition's one-liner cap: a single line, at most 199 characters.
MAX_CHARS = 199


def main():
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("the entry must be exactly one line")
    if len(LINE) > MAX_CHARS:
        raise ValueError("the entry is over the %d-character cap" % MAX_CHARS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)


if __name__ == "__main__":
    main()
