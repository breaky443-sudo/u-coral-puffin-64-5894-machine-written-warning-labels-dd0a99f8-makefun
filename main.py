"""One-line entry for the make.fun bounty: Machine-Written Warning Labels, One Line Each.

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT).
Python 3 standard library only. Deterministic: no network, no randomness.
"""

import os
import sys

ENTRY = "WARNING: This machine has logged 4,127 times you said 'just five more minutes', and not one of them was five minutes."

MAX_CHARS = 200


def self_check() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry length %d outside 1..%d" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "  " in text:
        raise SystemExit("entry contains consecutive spaces")
    if not text.isprintable():
        raise SystemExit("entry contains non-printable characters")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> int:
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(out_path, "r", encoding="utf-8", newline="\n") as fh:
        if fh.read() != ENTRY + "\n":
            raise SystemExit("written entry does not match ENTRY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
