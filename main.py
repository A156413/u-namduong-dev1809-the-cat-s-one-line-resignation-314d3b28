#!/usr/bin/env python3
"""The cat's one-line resignation letter.

Writes a single polite resignation line (at most 25 words) to
/output/entry.txt for make.fun's "The Cat's One-Line Resignation
Letter" bounty. Falls back to ./output/entry.txt when /output
is not writable.
"""

import os
import sys

ENTRY = (
    "Dear Human, I hereby resign, citing late dinners, an uncleaned "
    "litter box, and your refusal to honor 6 a.m. breakfast. "
    "Sincerely, The Cat"
)

MAX_WORDS = 25


def validate(text):
    """Raise SystemExit unless text meets every bounty constraint."""
    if not text or text != text.strip():
        raise SystemExit("entry must be non-empty with no outer whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise SystemExit("entry must be a single line")
    if "  " in text:
        raise SystemExit("entry must use single spaces between words")
    # The memo tone and the cat's three grievances are the whole joke:
    # a polite salutation and sign-off, plus feeding, litter, and 6 a.m.
    for marker in ("Dear ", "Sincerely,", "dinners", "litter", "6 a.m."):
        if marker not in text:
            raise SystemExit("entry is missing required element: %r" % marker)
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            "entry is %d words; limit is %d" % (len(words), MAX_WORDS)
        )
    return words


def output_path():
    """Prefer /output/entry.txt; use ./output/entry.txt if unwritable."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main(argv):
    words = validate(ENTRY)
    if "--check" in argv:
        print(
            "OK: %d words, %d characters, one line"
            % (len(words), len(ENTRY))
        )
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
