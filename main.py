#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse entry.

Writes one line (at most 200 characters) to /output/entry.txt: the excuse
that comes right after "it works on my machine".

The confession: a leftover hackathon cron job restarts the worker on the
author's laptop every 60 seconds, so a crash from March was never fixed,
only swept away before anyone noticed. Production has no such janitor,
which is why it fails everywhere else. The exact thing that differed is
the cron job, the concrete details are the 60-second restart, the March
crash and the 9 a.m. standup it had to beat, and the punch is saved for
the end: a tiny janitor hiding the body.

Python standard library only. No network, no files read outside the repo.
The line is a fixed constant: the program is deterministic.
"""

import os

LINE = (
    "because a hackathon cron restarts my laptop's worker every 60 "
    "seconds — I never fixed the March crash, I hired a tiny janitor "
    "to hide the body before the 9 a.m. standup."
)

MAX_CHARS = 200  # competition gate: /output/entry.txt, 1-200 characters


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert "\n" not in text and "\r" not in text and "\t" not in text, (
        "entry must be a single clean line"
    )
    assert 1 <= len(text) <= MAX_CHARS, (
        f"line is {len(text)} chars, gate is 1-{MAX_CHARS}"
    )
    assert text.strip(), "line must not be blank"


def main() -> None:
    validate(LINE)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip guard: the bytes on disk must decode back to the line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "round-trip mismatch in entry.txt"
    print(f"wrote {len(LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()
