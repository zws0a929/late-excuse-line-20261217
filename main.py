"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single line (at most 140 characters) to
/output/entry.txt.  The joke aims for the sweet spot the brief
asks for: ridiculous, yet just believable enough to say out
loud to a manager with a straight face.
"""

import os

# Drafts considered while shaping the line:
# - "My alarm clock filed for overtime and refused to ring."
# - "I was held hostage by a very persuasive snooze button."
# - "Traffic was fine; my motivation took the scenic route."
# The winner below wins on the fresh twist: the calendar, not
# the commuter, is the one who showed up late, and loyalty to
# it sounds almost noble said out loud.
LINE = (
    "Sorry I'm late — my calendar marked today as a holiday, "
    "and I didn't want to make it feel wrong in front of everyone."
)


def build_entry():
    """Return the one line, newline-terminated."""
    return LINE + "\n"


def main():
    text = build_entry()
    assert 1 <= len(text) <= 140, len(text)
    assert text.count("\n") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
