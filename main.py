#!/usr/bin/env python3
# Revision: gave the clock an effective-immediately resignation date,
# which reads funnier than a vague threat to stop ringing.
"""The alarm clock's own excuse for not waking you, in its voice.

Drafts were scored on whether the clock sounds like a long-suffering
employee rather than a gadget: it has a shift, a boss who throws it,
and a breaking point. The strike line won because the throw becomes a
performance review and the clock finally files a grievance.
"""

import os
import sys

MAX_CHARS = 200

# (line, clock's voice, grievance, twist) -- hand-scored, 0-5 each.
CANDIDATES = [
    ("Sorry, my batteries died in the night and nobody noticed until it was too late.", 2, 2, 1),
    ("I did ring at seven; you slapped me silent and promoted the snooze button to manager, so take it up with him.", 5, 5, 4),
    ("After nine years of being thrown across the room, I assumed this morning was finally my day off.", 5, 5, 4),
    ("You set me for 7 A.M. and then whispered 'five more minutes' like we had negotiated something.", 4, 4, 3),
    ("I rang at 7, you threw me across the room, and I took that as my performance review: effective immediately, I'm on strike.", 5, 5, 5),
    ("Every morning I scream and you call it a personality flaw; today I tried being supportive and silent.", 4, 4, 4),
]


def pick(candidates):
    """Return the highest-scoring excuse that fits the gate."""
    valid = [c for c in candidates if 0 < len(c[0]) <= MAX_CHARS and "\n" not in c[0]]
    if not valid:
        raise ValueError("no candidate fits the one-line limit")
    return max(valid, key=lambda c: c[1] + c[2] + c[3])[0]


def main():
    line = pick(CANDIDATES)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    else:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
