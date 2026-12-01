import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import roast_line

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR')
roast_line.write_entry(Path(output_dir) / 'entry.txt' if output_dir else Path('/output/entry.txt'))
