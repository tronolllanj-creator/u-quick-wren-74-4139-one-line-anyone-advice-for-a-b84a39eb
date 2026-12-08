import os
LINE = "Empty one drawer today and let the sudden expanse of that small clearing remind you how to begin."
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)  # entry.txt holds exactly one line
open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8').write(LINE)