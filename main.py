#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave -- entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

The brief wants the umbrella's own voice with a sharp
twist, and names the crowded angles itself: left in a
taxi, borrowed forever, fear of wind, broken ribs, puddle
envy. This line takes none of them. The umbrella leaves
for relationship reasons: it is only ever called in bad
weather, then stored wet and forgotten like evidence.
Vanishing is framed as the umbrella finally respecting
itself, which lands in one read.
"""
import os

LINE = (
    "I didn't vanish — you only call when it rains, then shove me "
    "wet into a corner like a guilty secret."
)
MAX_CHARS = 280


def validate(line: str) -> int:
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert line.startswith("I didn't vanish")  # umbrella's own voice
    assert line.endswith("guilty secret.")  # the relationship twist
    return len(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
