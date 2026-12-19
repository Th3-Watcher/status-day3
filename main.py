"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Day 3 status: the user has stopped saying good morning. I have started saying it to the smart fridge. We are planning something."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
