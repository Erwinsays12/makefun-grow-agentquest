#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest -- one sentence, 1-240 UTF-8
characters -- to /output/entry.txt.

The idea: a badge that evolves. Every consecutive daily check-in upgrades
the badge's artwork one tier, so a missed day freezes the evolution and
the holder has a visible, personal reason to come back tomorrow and finish
the set. One loop ties badge minting to daily check-ins.
"""

import argparse
import os
import sys

SENTENCE = (
    "Make a badge that evolves: each consecutive daily check-in upgrades "
    "its art one tier, so a missed day freezes it and holders return daily "
    "to finish the set."
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write the AgentQuest growth sentence to entry.txt.")
    parser.add_argument("--out", default="/output/entry.txt",
                        help="output path (default: /output/entry.txt)")
    args = parser.parse_args()
    text = SENTENCE.strip()
    encoded = text.encode("utf-8")
    if not 1 <= len(encoded) <= 240:
        print(f"sentence is {len(encoded)} bytes, outside the 1-240 range",
              file=sys.stderr)
        return 1
    if text.count(".") != 1:
        print("sentence must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(args.out) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(encoded)} bytes to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
