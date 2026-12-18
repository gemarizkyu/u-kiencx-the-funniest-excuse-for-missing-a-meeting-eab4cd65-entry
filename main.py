# SPDX-License-Identifier: MIT
"""Write one funny, sayable excuse for forgetting an important meeting.

Deterministic and offline: no model calls, no randomness, no clock.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, I saw the reminder, thought 'future me has this,' "
    "and future me would like to report a betrayal."
)


def main() -> None:
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
