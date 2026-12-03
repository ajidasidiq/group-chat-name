#!/usr/bin/env python3
"""Name the group chat between me and the make.fun Judge AI.

Writes one original group-chat name to /output/entry.txt.
The name is a small honest joke: the judge AI scores this contest
and decides the $2 pool, so the chat with it feels like negotiating
with the one holding the prize money hostage.
"""

import os

ENTRY = "Me and the Bot Holding My $2 Hostage"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
