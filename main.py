import os
from pathlib import Path

LINE = "Santa's Warm-Up Dasher, Stretched Since June"

assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range"
assert not LINE.startswith('"') and not LINE.endswith('"'), "no quoting whole line"
assert "\n" not in LINE and "\r" not in LINE, "line must be single line"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
