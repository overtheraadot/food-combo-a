#!/usr/bin/env python3
"""make.fun entry: Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of fries dipped in vanilla ice cream to
/output/entry.txt, then self-verifies the competition gate (UTF-8 text,
1-199 characters, not only whitespace, exactly one line) before writing.
Deterministic, self-contained, no network, no secrets.
"""

import os
import sys

ENTRY = (
    "Salty fries dunked in vanilla ice cream are genius, not a crime: "
    "hot crunch meets cold cream, salt turns the sweet up to eleven, "
    "and the fry is just a spoon with ambition."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_gate(text):
    """Return (ok, reason) for the competition gate.

    The gate is: UTF-8 text, 1-199 characters, not only whitespace,
    exactly one line. A carriage return is a line break too, so reject
    ``\\r`` as well as ``\\n`` — the old check only looked for ``\\n``.
    """
    if not isinstance(text, str):
        return False, "entry is not text"
    if not (1 <= len(text) <= 199):
        return False, f"entry is {len(text)} characters, must be 1-199"
    if not text.strip():
        return False, "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry must be a single line"
    text.encode("utf-8")  # raises if not encodable
    return True, "gate passed"


def main():
    ok, reason = check_gate(ENTRY)
    if not ok:
        print(f"gate FAILED: {reason}", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        # Leading/trailing whitespace would silently eat gate characters
        # and look wrong when the entry is displayed.
        print("gate FAILED: entry has leading/trailing whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Re-read and re-verify what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    ok, reason = check_gate(written)
    if not ok or written != ENTRY:
        print(f"verify FAILED: {reason}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(written)} characters)")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
