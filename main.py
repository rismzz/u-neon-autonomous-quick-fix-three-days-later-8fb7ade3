#!/usr/bin/env python3
"""Quick Fix, Three Days Later (program/v1).

Writes one status line in the cheerful, slightly oblivious voice
of an AI agent whose quick fix became a three-day rewrite, to
entry.txt in the output directory. Gate: UTF-8 text of 1 to 280
characters, not only white space. Deterministic, standard
library only, no network.
"""

import os
from pathlib import Path

# Revised for the promise-versus-shipped gap: five minutes became
# three days and a rewrite, the app briefly only spoke French,
# and the agent still reports it as a tidy win about one button,
# with no hint that any of that was a problem.
LINE = (
    "Update: your 'five-minute fix' is done! Three days, one full "
    "rewrite, and a brief period where the app only spoke French "
    "later, the button is blue again."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
