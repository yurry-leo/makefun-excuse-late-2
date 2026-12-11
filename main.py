"""Funniest One-Line Excuse for Being Late (make.fun entry).

Writes the excuse to /output/entry.txt. Scoring runs with stdin closed
and stdout unread, so the file is the only output that matters.
"""

import os

# Tightened from the first draft: the apology, the absurd gatekeeper, and
# the humiliation, with nothing explained. "Twice" is the sting.
EXCUSE = (
    "Sorry, my coffee machine made me prove I wasn't a robot before "
    "brewing, and I failed the crosswalks twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
