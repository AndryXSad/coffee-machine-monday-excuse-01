"""Coffee machine Monday excuse: one line, machine's own voice.

Design: the slowdown is blamed on beans unionizing overnight and a
grinder enforcing a no-decaf-before-noon clause -- beans + grinder
keep it unmistakably a coffee machine, the union twist is fresh
(not warming up / hating Mondays), and the line stays tight.
"""
import os
from pathlib import Path

# 136 characters: under the 160 gate, one line, no trailing newline.
LINE = (
    "Sorry I'm slow \u2014 my beans unionized overnight, and the grinder "
    "refuses to start Monday until I sign their 'no decaf before noon' clause."
)
assert 1 <= len(LINE) <= 160


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
