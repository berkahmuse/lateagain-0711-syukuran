#!/usr/bin/env python3
"""Write one believable, funny excuse for being late.

The excuse uses an everyday-technology angle: devices that are meant
to help quietly cooperate against their owner.  The output is a
single English sentence, kept inside the competition length gate.
"""

import os
from pathlib import Path


# Final line: the alarm does its job, then the watch overrules it and
# the phone agrees -- help escalating into a small, polite mutiny,
# with the punchline saved for the very last words.
EXCUSE = (
    "My alarm rang once, my watch told my phone I was in deep sleep, "
    "and together they decided my health mattered more than my job."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse length {len(text)} outside gate")
    if not text.endswith("."):
        raise ValueError("excuse must end with a full stop")
    if text.count(".") != 1:
        raise ValueError("excuse must be exactly one sentence")
    return text


def output_path() -> Path:
    """Resolve the entry path, honouring OUTPUT_DIR when set."""
    base = os.environ.get("OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    sentence = validate(EXCUSE.strip())
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(sentence + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(sentence)} chars)")
    print(sentence)


if __name__ == "__main__":
    main()
