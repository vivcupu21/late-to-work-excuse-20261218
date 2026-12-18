"""Write the stored entry text to the make.fun output directory.

Stdlib only. The entry text lives beside this file as entry.txt and is
copied byte-for-byte so the judged artifact is exactly the stored text.
"""

import os
import sys

MAX_CHARS = 500
MIN_CHARS = 1


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as handle:
        return handle.read()


def validate(raw):
    text = raw.decode("utf-8")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry length %d outside 1..500" % len(text))
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    raw = load_entry()
    validate(raw)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as handle:
        handle.write(raw)
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != raw:
        raise ValueError("read-back mismatch")
    print("wrote %d bytes to %s" % (len(written), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
