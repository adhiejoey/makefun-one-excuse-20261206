#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry copier (stdlib only).

Reads entry.txt next to this file, validates it against the RULES.txt
gate (UTF-8, 1-200 characters, not only whitespace, one line) plus a
topic guard (must mention a delay and the game/studio), then copies it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
"""

import os
import re
import sys
from pathlib import Path

MAX_CHARS = 200
MIN_CHARS = 1

# Topic guard: the line must read as an excuse for a delayed game.
# Whole-word matches only, so a word merely containing "game" cannot pass.
DELAY_WORDS = ("delay", "delayed", "delaying", "postpone", "postponed")
GAME_WORDS = ("game", "studio", "boss", "npc", "launch")


def fail(message: str) -> "SystemExit":
    print(f"entry gate failed: {message}", file=sys.stderr)
    return SystemExit(1)


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        raw = source.read_bytes()
    except OSError as exc:
        raise fail(f"cannot read entry.txt: {exc}") from exc
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise fail(f"entry.txt is not valid UTF-8: {exc}") from exc

    # One line: a single trailing newline is allowed, nothing else.
    body = text[:-1] if text.endswith("\n") else text
    if "\n" in body or "\r" in body:
        raise fail("entry.txt must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in body):
        raise fail("entry.txt contains control characters")
    if not body.strip():
        raise fail("entry.txt is empty or only whitespace")
    if len(body) < MIN_CHARS or len(body) > MAX_CHARS:
        raise fail(
            f"entry is {len(body)} characters, outside the 1-200 limit"
        )
    # One sentence: exactly one sentence terminator, at the very end.
    terminators = sum(1 for ch in body if ch in ".!?")
    if terminators != 1 or body[-1] not in ".!?":
        raise fail("entry must be exactly one sentence")
    lowered = body.lower()
    if not any(re.search(rf"\b{re.escape(w)}\b", lowered) for w in DELAY_WORDS):
        raise fail("entry does not mention a delay")
    if not any(re.search(rf"\b{re.escape(w)}\b", lowered) for w in GAME_WORDS):
        raise fail("entry does not mention the game/studio")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(raw)
    # Verify the copy landed byte-for-byte.
    if out_path.read_bytes() != raw:
        raise fail("written entry.txt does not match the source")
    print(f"wrote entry.txt ({len(body)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
