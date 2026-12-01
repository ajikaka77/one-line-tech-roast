import os
from pathlib import Path


LINE = "I built an app to never forget my ideas — I forgot to finish building it."
output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) if "MAKEFUN_OUTPUT_DIR" in os.environ else Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
