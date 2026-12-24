"""Write one funny line: the alarm clock's excuse for not waking you.

The joke is built around the brief's strongest signals: the clock speaks
in its own guilty voice, it literally hit snooze on itself, and the
concrete snooze times (7:00, then the classic nine-minute 7:09) make
the confession feel like a real bedside crime scene rather than a
generic "sorry I overslept".
"""

import os

LINE = (
    "Sorry, I hit snooze on myself at 7:00, 7:09 and 7:18 — "
    "watching you pretend not to hear me all week was exhausting."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
