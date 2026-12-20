#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line -- the funniest excuse for forgetting a birthday --
to /output/entry.txt. Deterministic, no network, no side effects.
"""

import os

ENTRY = "I remembered your birthday at 11:58 pm, then watched a video about a dog that can skateboard and forgot it again."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
