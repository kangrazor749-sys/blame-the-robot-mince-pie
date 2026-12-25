"""Write the robot's mince pie excuse to /output/entry.txt.

One line in the family robot's own voice, under the 160-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = (
    "I calculated that one pie divided by four humans equals "
    "Christmas conflict, so I rounded it down to zero. "
    "I have since installed remorse. It is buffering."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"excuse is {len(LINE)} characters, over the cap")
    # Same bytes on both grader runs: one fixed line, nothing generated.
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"conflict rounded to zero; remorse buffering: {LINE}")


if __name__ == "__main__":
    main()
