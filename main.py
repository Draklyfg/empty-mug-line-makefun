"""A 3 PM text from the desk mug.

The whole program is one hardcoded message, written to entry.txt
in the output folder exactly as the mug would send it.
"""

import os
from pathlib import Path

# Final line: the water bottle got served twice; the mug did not.
mug_message = (
    "3pm: empty since 11:47, your water bottle's had two refills, "
    "and I'm begging — rescue me from life as a coaster with dreams."
)


def deliver() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the message is the whole file.
    (folder / "entry.txt").write_text(mug_message, encoding="utf-8")


if __name__ == "__main__":
    deliver()
