#!/usr/bin/env python3
"""Invent a Word We Need — writes the entry (one invented word + its
one-line definition) to /output/entry.txt.

The word: fauxcall — pretending to be on a phone call to avoid talking
to someone.

Why it wins the brief:
- Real gap: everyone has done it — thumb to ear, fake "yeah, uh-huh"
  to dodge a stranger, a street seller, an ex across the room — and
  no word exists for it. "Fake call" is a phrase, not a word.
- One reading: the definition lands the first time. Faux (fake) +
  call: the meaning is in the parts, and the parts are in the order
  you say them.
- Sayable, spellable, memorable: two beats, faux-call, eight letters,
  no silent traps, no odd clusters. It works as a noun ("a quick
  fauxcall got me out of it") and a verb ("she fauxcalled her way
  past the fundraiser").
"""

import os

WORD = "fauxcall"
DEFINITION = "pretending to be on a phone call to avoid talking to someone."
ENTRY = WORD + " \u2014 " + DEFINITION


def validate_entry() -> None:
    """Check the entry against the brief's hard limits before writing it.

    One invented word, one line, at most 140 characters, opening with the
    word itself — every rule the brief states, enforced here so a bad
    entry can never reach /output/entry.txt.
    """
    assert ENTRY.count("\n") == 0, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 140, "entry must be at most 140 characters"
    assert len(WORD.split()) == 1, "word must be a single token"
    assert WORD.isalpha() and WORD.islower(), "word must be lowercase letters"
    assert DEFINITION.strip(), "definition must not be empty"
    assert ENTRY.startswith(WORD + " "), "entry must open with the word"


def main() -> None:
    validate_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
