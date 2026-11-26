#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes one line, 1-240 characters, as the office printer's comeback
to the jams, the error codes and the thumps, to /output/entry.txt,
for the make.fun bounty u-mang-the-printer-finally-answers-8fbf0907.

The printer's voice: weary, literal, faintly passive-aggressive,
with the flat logic of a device that has counted every sheet it ever
fed. 214,006 pages printed; the jams arrive exactly when they matter
most — not a malfunction, seniority. The error code opens the joke,
the exact page count sells the machine's memory, and "seniority"
lands the comeback in one read.
"""

import os

LINE = (
    "Error 404: your document was never my problem. I've printed "
    "214,006 pages and jammed exactly when it mattered most — that's "
    "not a malfunction, that's seniority."
)


def main():
    # Gate the sealed scorer enforces: 1-240 chars, a single line.
    line = LINE.strip()
    if not 1 <= len(line) <= 240:
        raise ValueError("line must be 1-240 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
