#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line — make.fun entry.

Writes exactly one status line (126 characters, within the 1-140
character gate) for a production outage at 3 a.m.: calm for the tired
engineer and the nervous customer, with a real smile in one breath.
Writes to entry.txt in $MAKEFUN_OUTPUT_DIR, or to /output/entry.txt
when that environment variable is unset or empty. Standard library
only; no network access.
"""

import os
import stat
from pathlib import Path

# The entry: 126 characters, one line.
ENTRY = (
    "3 a.m. outage: culprit is one expired certificate in a trench coat, "
    "being escorted out now. Your data never left the building."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "status line must fit the 140-character gate"
    assert "\n" not in ENTRY, "status line must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644


if __name__ == "__main__":
    main()
