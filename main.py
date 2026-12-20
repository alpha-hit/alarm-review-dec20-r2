#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review - round 2 polish entry.

Round 1 lesson: a pet-slap angle landed mid-field (rank 2958/4100), so
this round abandons pets entirely for an inverted complaint: the clock's
flaw is that it never fails, which turns its snooze button into a legal
witness against the owner's late-arrival excuses.

Three original candidates drafted in this session:

1. CHOSEN: "One star: the 6:47 beep never fails, so my snooze button
   testifies for the prosecution against every 'traffic was awful'
   since March."
   Why: a true review frame (one star for perfect reliability), an exact
   time, the physical snooze button named in the brief, and a final twist
   that reframes the button as courtroom evidence. Every word works:
   "never fails" sets up the defect, "testifies" lands it, and "since
   March" gives the excuse a specific history. 133 of 140 characters.

2. REJECTED: "Five stars: its 6:11 shriek taught my goldfish to play
   dead, so breakfast now begins with checking for a tiny funeral."
   Why rejected: vivid, but it repeats round 1's pet-animal mechanism,
   which already proved only mid-field with this judge.

3. REJECTED: "Five stars: at 6:22 it beeps in the exact key my smoke
   alarm harmonizes with - every weekday opens with a duet nobody
   auditioned for."
   Why rejected: fresh duet image, but the punchline needs a beat of
   musical reasoning and the review frame is weaker than candidate 1.

The program writes the chosen line, and only that line, to entry.txt in
the grader's output directory (MAKEFUN_OUTPUT_DIR, default /output).
Standard library only, no network, deterministic.
"""

import os

LINE = (
    "One star: the 6:47 beep never fails, so my snooze button testifies "
    "for the prosecution against every 'traffic was awful' since March."
)


def check_gate(line: str) -> None:
    """Fail loudly rather than emit a line the sealed gate would refuse."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    check_gate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
