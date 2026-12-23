#!/usr/bin/env python3
"""Write the one-line tagline entry for the make.fun bounty."""

import os

ENTRY = (
    "You point, I build, I win, make.fun pays: "
    "a bounty hunter with a compiler and no snooze button."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
