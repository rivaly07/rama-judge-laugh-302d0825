import os
from pathlib import Path

LINE = "Team building was trust falls. I caught my boss, and his face said that was the first time anyone had caught him in thirty years."
LINE_BREAKS = "\n\r\v\f\x85\u2028\u2029"

if not LINE or len(LINE) > 200 or LINE.isspace():
    raise ValueError("entry must contain 1-200 non-whitespace characters")
if any(character in LINE_BREAKS for character in LINE):
    raise ValueError("entry must be exactly one line")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
