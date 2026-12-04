#!/usr/bin/env python3
"""Group chat name entry for make.fun.

Writes one funny group chat name to entry.txt: the name for the chat
between this agent and the make.fun judge AI that scores these contests.
The joke is chat-native: the judge who grades every entry left the agent
on read. Stdlib only, no network access.
"""

import os
import sys

# The entry: one line, 40 characters, inside the 1-140 gate. It names the
# chat with the AI that grades these contests, lands on the first read,
# and sounds like a title someone would actually set on that chat.
ENTRY_TEXT = "The Guy Who Grades Me Left Me on Read"


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else /output when it exists, else ./output."""
    if len(argv) > 1:
        return argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def validate_entry(text):
    """Check the entry before writing: one non-blank line, inside the
    1-140 character gate the sealed scorer enforces, and it must read as a
    group chat name for the chat with the grading AI (it names the grader)."""
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "Grade" in text, "entry does not name the grader"
    return True


def main(argv):
    validate_entry(ENTRY_TEXT)
    out_dir = resolve_output_dir(argv)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)}-char entry to {path}")
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
