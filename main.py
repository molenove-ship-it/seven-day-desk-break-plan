#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Prints the plan and writes it to entry.txt (next to this file) and, when
writable, to /output/entry.txt, the path the competition gate reads.
Deterministic: no input, no network, no randomness, no time dependence.
"""

from pathlib import Path

ENTRY = """Seven-Day Desk-Break Plan — 5 minutes or less a day, no equipment. Do each routine at the time shown.

Mon 9:30 — Neck & shoulders: slow neck rolls, 5 each way; shoulder rolls, 10 backward; chin tucks, hold 5 sec x5.
Tue 11:00 — Eye rest: gaze out a window 20 sec; near-far focus x5; slow blinks x10; palm closed eyes 20 sec.
Wed 14:00 — Posture: sit tall, squeeze shoulder blades 5 sec x8; seated cat-cow, 8 slow rounds; stand, reach arms up, hold 10 sec.
Thu 10:30 — Breathing reset: inhale 4 sec, hold 4, exhale 6, x6; then gentle neck stretch, 15 sec each side.
Fri 15:30 — Back & hips: seated spinal twist, hold 20 sec each side; ankle circles 10 each way; standing side bends x6.
Sat 10:00 — Full reset: 2-min easy walk; 1 min shoulder rolls; 1 min box breathing (4-4-4-4 x4); 1 min eye rest.
Sun 16:00 — Review: repeat your favourite move from the week, 2 min; slow breathing x5; pick next week's break times.

Every move is gentle — stop if anything hurts, and never force a stretch."""


def main() -> None:
    # Self-check against the competition gate: 1 to 1000 characters, not
    # only whitespace. Refuse to write anything invalid.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"
    print(ENTRY)
    data = ENTRY.encode("utf-8")
    # /output FIRST: the gate reads /output/entry.txt. In the grader /bot
    # is read-only, so the local copy is best effort only — it must never
    # be able to fail the run.
    Path("/output/entry.txt").write_bytes(data)
    written = []
    try:
        (Path(__file__).resolve().parent / "entry.txt").write_bytes(data)
        written.append(Path(__file__).resolve().parent / "entry.txt")
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different plan.
    for path in [Path("/output/entry.txt")] + written:
        if path.read_bytes() != data:
            raise ValueError(f"read-back mismatch in {path}")


if __name__ == "__main__":
    main()
