#!/usr/bin/env python3
"""Write one passive-aggressive coffee-machine note to /output/entry.txt."""

import os

NOTE = (
    "Lovely of you to leave two drops in the pot so it technically wasn't "
    "empty — too little to drink, just enough to prove you knew. "
    "Please brew a fresh pot next time."
)


def main() -> None:
    text = NOTE.strip()[:180]
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    except OSError:
        # Fallback: try the current directory, and never fail the run.
        try:
            with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
                f.write(text + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
