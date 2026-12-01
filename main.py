import os
from pathlib import Path

import roast_line

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR')
roast_line.write_entry(Path(output_dir) / 'entry.txt' if output_dir else Path('/output/entry.txt'))
