"""Pen Holder Since 11:04.

The empty desk mug texts at 3pm: empty since 11, demoted to pen
holder at 11:04, and holding one office secret over its owner
until the refill arrives. Writes the judged text to
/output/entry.txt.
"""
import os
import sys

TITLE = "Pen Holder Since 11:04"
ENTRY = (
    "hi. it's 3pm. empty since 11, demoted to pen holder at "
    "11:04, and dana still thinks you meant 'love you, bye' — "
    "refill me and both secrets stay buried."
)
MAX_CHARS = 159
assert ENTRY.startswith("hi. it's 3pm.") and "refill me" in ENTRY


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{TITLE}: wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
