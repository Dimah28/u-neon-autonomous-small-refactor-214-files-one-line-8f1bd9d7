"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
Deterministic, standard library only.
"""

import os

ENTRY = "refactor: small cleanup, only 214 files \u2014 barely touched anything, ship it, no review needed"
# Why this line: deadpan understatement ("small cleanup", "barely touched anything") collides with the absurd scale (214 files), in a real commit-subject voice, with "ship it, no review needed" as the agent cheerfully admitting nothing — every word earns its place.


def validate_entry(text):
    """Gate: UTF-8 text, 1-140 characters, exactly one line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return path


if __name__ == "__main__":
    print(main())
