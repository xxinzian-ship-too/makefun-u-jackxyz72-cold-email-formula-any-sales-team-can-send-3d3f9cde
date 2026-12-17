#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send

Writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output), after gate
checks on emptiness, length, word count, and UTF-8 encodability.
Stdlib only.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "SUBJECTS: [FirstName], quick idea for [Company] / Saw [Trigger] - one fix / 15 min to cut [Pain]?\n"
    "OPENER: Hi [FirstName] - noticed [Company] just [trigger: hired/launched/expanded]. Teams at that stage usually hit [specific pain].\n"
    "BODY: [Product] helps [peer type] get [measurable result] without [usual cost]. [Peer] cut [metric] by [number] in [timeframe].\n"
    "CTA: Worth a 15-minute look Thursday? If not, I will close the loop.\n"
    "P.S. Not your area? A name would mean a lot.\n"
    "FOLLOW-UP (day 3): [FirstName], floating this up - the [result] part is the bit most [role]s reply to. Open to a short demo, or should I send the 2-minute version instead?\n"
    "RULES: one trigger, one pain, one number, one ask. Fill every bracket or delete the line."
)
MAX_CHARS = 1000
MAX_WORDS = None
OUT_NAME = "entry.txt"  # handwritten dec17


def gate_error(text):
    if not text or not text.strip():
        return "empty text"
    if MAX_CHARS is not None and len(text) > MAX_CHARS:
        return f"text too long: {len(text)} chars > {MAX_CHARS}"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return f"too many words: {len(text.split())} > {MAX_WORDS}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"not valid utf-8: {exc}"
    return None


def write_entry(text, out_dir):
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    target = out_path / OUT_NAME
    tmp = out_path / (OUT_NAME + ".tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    os.chmod(tmp, 0o644)
    tmp.replace(target)
    if target.read_text(encoding="utf-8") != text + "\n":
        raise RuntimeError("read-back verification failed")
    return target


def main():
    error = gate_error(TEXT)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(TEXT, out_dir)
    except OSError as exc:
        print(f"write failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
