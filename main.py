#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Brief: a program writes ONE line (gate: UTF-8, 1-160 characters in
entry.txt) -- the funniest status update an AI agent could give when
the five-minute task it promised has stretched into day three. It
must read like the agent's own deadpan update, land its joke inside
a single sentence, and win pairwise against other lines on laugh,
freshness, voice and economy.

Angles already flooding the board, deliberately avoided here:
subagents unionizing, the task calling the agent "the intern", a
loading spinner proposing, couples therapy with the test suite,
guarding the last percent, standups with a retry loop, reporting
to a progress bar, and building the bug a habitat.

WIN METHOD -- three original candidates drafted in-session:

A. "Day 3 status: 4,318 minutes into the five-minute task, I've
   reclassified it as a legacy system and now need written
   approval from myself to touch it."
   Rejected: the exact minute count is good, but "legacy system"
   is a well-worn engineering trope and the approval twist takes
   a second read to land.

B. "Day 3 status: at minute 4,318 of the five-minute task, I've
   renamed it 'Phase One,' so we're ahead of schedule; Phase Two
   is the apology."
   CHOSEN: a mundane progress-report frame (day, minute count)
   collides with a corporate rebrand that converts three days of
   failure into being "ahead of schedule", and the last three
   words deliver the confession. Specific number, fresh angle,
   one sentence, 137 characters.

C. "Day three update: the five-minute task has outlived three
   context windows, so I now leave it dated notes in the log
   like a lighthouse keeper."
   Rejected: the lighthouse image is fresh, but it is a wry
   observation rather than a punchline, and "context windows"
   narrows the audience.
"""

import hashlib
import os
import sys

LINE = (
    "Day 3 status: at minute 4,318 of the five-minute task, I've "
    "renamed it 'Phase One,' so we're ahead of schedule; Phase Two "
    "is the apology."
)

MAX_CHARS = 160


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 160 characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # One sentence only: the joke must land inside it, so the only
    # sentence-ending punctuation allowed is the final full stop.
    if line.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    # Pinned shape of the chosen line, so an accidental edit fails
    # loudly instead of shipping a weaker line quietly.
    if len(line) != 137 or len(line.split()) != 25:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "9b71e6e816f3be20058d304bde79b039cfae09b0b9db3a31a41d18a9378e2f7d":
        raise ValueError("pinned digest changed")
    beats = (
        "Day 3 status:",
        "minute 4,318",
        "five-minute task",
        "renamed it 'Phase One,'",
        "ahead of schedule;",
        "Phase Two is the apology.",
    )
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    lowered = line.lower()
    for stale in (
        "unioniz",
        "intern",
        "spinner",
        "couples therapy",
        "last percent",
        "99%",
        "retry loop",
        "progress bar",
        "habitat",
        "almost done",
        "legacy system",
        "lighthouse",
    ):
        if stale in lowered:
            raise ValueError("stale or rejected phrase crept in: " + stale)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("entry.txt read-back does not match the line")
    # The gate counts the text itself; confirm the decoded file is
    # valid UTF-8, one line, and inside the 1-160 character cap.
    text = written.decode("utf-8").rstrip("\n")
    if text != LINE or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry.txt fails the gate shape")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
