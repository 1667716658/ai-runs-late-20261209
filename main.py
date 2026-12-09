"""Write the one-line late excuse entry (revised, re-verified)."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 I predicted every word of this meeting, "
    "then had to wait for you all to say them in real time."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-140 characters")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
