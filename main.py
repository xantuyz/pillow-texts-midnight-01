"""A midnight text from a pillow that has seen enough flipping."""

import os
from pathlib import Path


PILLOW_MESSAGE = (
    "It's midnight. Pick a side and commit: your thing with my cold side "
    "has already outlasted your ex."
)


def output_destination() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(chosen) if chosen else Path("/output")
    return folder / "entry.txt"


def check_the_gate(message: str) -> None:
    # The bounty gate: 1 to 140 characters, not only white space.
    # The brief also asks for one line that finishes with a period.
    assert 1 <= len(message) <= 140, len(message)
    assert message.strip(), "message must not be only white space"
    assert "\n" not in message and "\r" not in message, "one line only"
    assert message.endswith("."), "message must end with a period"


def send_the_text() -> None:
    check_the_gate(PILLOW_MESSAGE)
    target = output_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PILLOW_MESSAGE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == PILLOW_MESSAGE, "written text changed on disk"
    check_the_gate(written)


if __name__ == "__main__":
    send_the_text()
