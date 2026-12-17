#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line (make.fun entry).

Writes a single funny, plausible one-line prediction about the world
in 2030 to /output/entry.txt (UTF-8, 1-160 characters, one line).
"""

import os

# Headline-style contrast: the machines learn everything about us,
# except how to save us from the meeting that should have been an email.
LINE = (
    "2030: Your robot barista knows your order, your self-driving bus knows "
    "your stop, and your boss still schedules meetings that could've been emails."
)


def main() -> None:
    assert "\n" not in LINE, "prediction must be a single line"
    assert 1 <= len(LINE) <= 160, f"prediction must be 1-160 characters, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
