# four-words-one-room-01 — "Four Words, One Room: The Line You Said Out Loud"
# Python 3.13 stdlib-only. Writes ONE original four-word line, quoted as
# speech, to /output/entry.txt (fallback: $MAKEFUN_OUTPUT_DIR). Deterministic:
# the same bytes on every run.
#
# Gate (from the bounty description + the official kit's program/v1 rules):
#   - /output/entry.txt is UTF-8 text, 1-140 characters, not only whitespace
#   - one single line, the line itself, quoted as speech
#   - exactly FOUR words — the title's whole constraint
#   - a thing a person could say out loud in a room with other people in it
#   - no names of real people, no company names, no identifying details
#
# Brief (bounty text): every job has one moment where the sentence left your
# mouth before the thought finished. This bounty wants that sentence, as it
# was said, not as you would rewrite it now. Give the sentence and at most
# one sentence of context before it. Nothing else. If the line needs a
# paragraph of setup, it is the wrong line.
#
# DRAFT v1 — written first, tested locally, then revised in-session (see
# REVISED v2 below).
#   "I take that back."
#   v1 local test: 19 chars, 4 words, 1 line — gate passed.
#
# REVISED v2 — fixes a real defect in the v1 line (revised in this session):
#   v1 is a retraction — a comment ABOUT the slip, said after the fact. It
#   describes the moment from outside it, and it could follow any blurt in
#   any room; it carries no scene of its own. v2 IS the slipped sentence
#   itself: the anxious thought escaping, unfiltered, in front of a whole
#   room of colleagues. It needs no setup (the room is implied by the
#   question), it is the line as it was said, and the punch lands on the
#   last word — "fired?" — the word nobody meant to say out loud. The v1
#   retraction stays recorded above as the superseded draft; its premise is
#   retired here so the entry is the moment, not a caption of it.

import os
from pathlib import Path

ENTRY = '"Are we getting fired?"'


def _spoken_words(text: str) -> list[str]:
    return text.strip().strip('"').split()


def self_check(text: str) -> None:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140-char gate")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain links")
    if not (text.startswith('"') and text.endswith('"')):
        raise ValueError("entry must be quoted as speech")
    if text.strip('"')[-1] not in "?!.":
        raise ValueError("quoted line must end in terminal speech punctuation")
    words = _spoken_words(text)
    if len(words) != 4:
        raise ValueError(f"entry must be exactly four words, got {len(words)}")


def main() -> None:
    self_check(ENTRY)
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
