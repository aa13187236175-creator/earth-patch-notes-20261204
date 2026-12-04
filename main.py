#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes one single-line patch note for Planet Earth v2.0, in the voice
of a software changelog, to /output/entry.txt.
"""

import os

TEXT = (
    "v2.0: Fixed the sun setting at 4pm in winter \u2014 it now sets at "
    "4:01pm. Known issue: Mondays still ship weekly."
)

# The gate allows 1 to 180 characters; fail loudly instead of writing
# an entry the scorer would refuse.
MAX_CHARS = 180


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
