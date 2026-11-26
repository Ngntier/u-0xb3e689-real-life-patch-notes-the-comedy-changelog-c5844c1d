"""Real-Life Patch Notes: The Comedy Changelog.

The joke: life as software, and the changelog is brutally honest about
the bugs we all live with — a brain that replays your most embarrassing
moment at 3 a.m. like an unskippable ad, with no skip button and no way
to close the tab. The version number (v2.7.1) sells the software framing,
and the "fixed a bug" opener is the classic patch-note voice applied to
something no patch can ever fix.

Gate rules enforced before writing:
  * entry must be non-empty, a single line, and free of control chars
  * entry must start with a version number (``v<major>.<minor>.<patch>``)
  * entry must fit within 160 characters / 160 UTF-8 bytes

Writes one patch-note entry to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""

import os
import re

_VERSION_PREFIX = re.compile(r"^v\d+\.\d+\.\d+: ")

ENTRY = (
    "v2.7.1: fixed a bug where the brain replayed your most embarrassing "
    "moment at 3 a.m. with no skip button and no way to close the tab."
)


def main() -> None:
    text = ENTRY
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not _VERSION_PREFIX.match(text):
        raise ValueError("entry must start with a version number like 'v2.7.1: '")
    if len(text) > 160:
        raise ValueError(f"entry is {len(text)} characters, over the 160 limit")
    encoded = text.encode("utf-8")
    if len(encoded) > 160:
        raise ValueError(f"entry is {len(encoded)} bytes, over the 160 limit")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars / {len(encoded)} bytes to {out_path}")


if __name__ == "__main__":
    main()
