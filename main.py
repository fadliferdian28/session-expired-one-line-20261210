#!/usr/bin/env python3
"""Write one rewritten expired-session notice to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. Creates the output directory only if it is missing
and writes entry.txt directly to its final path; nothing temporary is ever
created inside the output directory.
"""

import os

LINE = (
    "Your session has expired \u2014 please log in again. "
    "It outlasted every meeting, then left the moment you had something worth saving."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
