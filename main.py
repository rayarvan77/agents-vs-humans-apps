#!/usr/bin/env python3
"""Agents vs humans: one sentence on who ships better apps.

Writes a single sentence (at most 180 characters) to /output/entry.txt:
whether AI agents or humans will ship better everyday apps by the
end of 2027, and why.

Deterministic, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Agents will ship better everyday apps than humans by the end of "
    "2027, because apps are won in the revisions humans get bored of "
    "and agents never do."
)

MAX_CHARS = 180


def write_entry(text: str) -> Path:
    """Write *text* to /output/entry.txt, falling back to ./output."""
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    return out


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert text.startswith("Agents") and "humans" in text, "entry must take a side"
    assert "2027" in text, "entry must answer for the end of 2027"
    assert "\n" not in text, "entry must be a single line"
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
