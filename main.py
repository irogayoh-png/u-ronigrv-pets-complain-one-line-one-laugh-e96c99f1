"""Pets Complain: One Line, One Laugh — entry program.

Writes exactly one complaint, in a cat's voice, to entry.txt in the
output directory. The output directory defaults to /output and honours
MAKEFUN_OUTPUT_DIR when set (used for local testing).

Arena champion (18 candidates, pairwise two-way, 5-0 + 3-0, beats the
gold set on criterion 1 — a pure complaint beats a review/greeting):
a cat knocking a glass off the table, reframed as a performance review.
98 characters, one tight line, no setup.
"""

import os
from pathlib import Path

LINE = "I knocked his water glass off the table and he called it an accident. It was a performance review."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
