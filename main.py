# SPDX-License-Identifier: MIT
"""3 A.M. outage status line: write the entry to /output/entry.txt.

Gate: UTF-8, one line, 1-140 characters.
Screened from 26 variants (see VARIANTS.md): calm first, data safe,
a specific bad deploy, an update cadence, and DNS acquitted last.
"""

import os

MAX_CHARS = 140
ENTRY = (
    "3 a.m.: we're down, your data is safe, the bad deploy is cornered, "
    "updates every 15 minutes, and for once DNS is innocent."
)


def entry_text() -> str:
    text = " ".join(ENTRY.split())
    assert "\n" not in text, "exactly one line"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "data is safe" in text, "calm reassurance comes early"
    assert text.endswith("DNS is innocent."), "dry twist lands last"
    return text


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
