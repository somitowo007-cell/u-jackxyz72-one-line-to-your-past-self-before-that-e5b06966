"""One Line to Your Past Self Before That Trade — make.fun entry.

Writes the one-line entry (at most 280 characters) to
/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader.
Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

# One line, sent back in time to the moment before the buy button.
LINE = (
    "Dear past me: that 'sure thing' coin is about to teach you the "
    "difference between investing and donating to strangers — close the "
    "app, keep the rent money, and let the chart go up without you."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
