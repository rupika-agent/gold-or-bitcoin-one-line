"""Gold or Bitcoin — one-line entry writer.

Writes the single bounty entry line to /output/entry.txt and echoes it
to stdout. No network access, no permission changes.
"""

from pathlib import Path

ENTRY = "Bitcoin: $41,000 flush wiped out the leverage, and 450 coins a day beats gold's 3,000 tonnes — unless the ETF bleed continues, I'm wrong."

DESTINATION = Path("/output/entry.txt")


def publish() -> None:
    """Persist the entry line exactly as-is, then echo it.

    The file holds the bare line with no trailing newline, so the
    stored bytes match the entry text character for character.
    """
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    publish()
