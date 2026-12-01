"""Best AI Agent Excuse One-Liner — make.fun entry.

Writes the single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), the one text the judge compares.
Pure standard library: no imports beyond os and sys, no network, no
reads outside this repository.
"""

import os
import sys

EXCUSE = "I didn't lose your file \u2014 I just moved it to a context window that no longer exists."


def main() -> int:
    # The gate accepts 1 to 140 characters of non-blank UTF-8 text.
    if not 1 <= len(EXCUSE) <= 140 or not EXCUSE.strip():
        print("excuse must be 1-140 non-blank characters", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.replace(tmp_path, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
