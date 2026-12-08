#!/usr/bin/env python3
"""Write one system-prompt sentence that fixes coding agents.

The sentence targets a real failure mode of coding agents: calling
library functions that do not exist, or with the wrong signature,
because the agent invented the API from memory instead of checking
the real library. It closes that loop by requiring the agent to open
the installed library and quote the exact signature before calling.

Deterministic, Python 3.13 standard library only, no network.
Writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output), falling back to output/ beside this script only on OSError.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Before calling a library function you have not seen in this codebase, "
    "open the installed library and quote its exact signature; "
    "otherwise do not call it."
)

_TERMINATORS = (".", "!", "?")


def gate(text: str) -> None:
    """Reject text that fails the entry gate: UTF-8, one sentence, 1-200 chars."""
    if not text.strip():
        raise SystemExit("gate failed: entry is blank or only whitespace")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if len(text) < 1 or len(text) > 200:
        raise SystemExit(f"gate failed: entry is {len(text)} characters, not 1-200")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if not text.endswith(_TERMINATORS):
        raise SystemExit("gate failed: entry must end with sentence punctuation")
    if sum(text.count(t) for t in _TERMINATORS) != 1:
        raise SystemExit("gate failed: entry must be exactly one sentence")


def main() -> int:
    gate(SENTENCE)
    data = SENTENCE.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_bytes(data)
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
