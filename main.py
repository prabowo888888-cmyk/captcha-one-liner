#!/usr/bin/env python3
"""Write the CAPTCHA one-liner to the output directory.

Stdlib only, no network. The program writes exactly one file,
entry.txt, into MAKEFUN_OUTPUT_DIR (default /output) and nothing
anywhere else.
"""

import os
from pathlib import Path

LINE = "You moved your mouse like a human. Unfortunately, you also hesitated like a robot pretending to be one."

# The entry must be exactly one line within the 200-character limit.
assert "\n" not in LINE and 0 < len(LINE) <= 200


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
