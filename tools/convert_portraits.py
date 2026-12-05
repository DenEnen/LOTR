#!/usr/bin/env python3
"""
convert_portraits.py
Resize fan-art in gfx/art/private_assets into EU5 portrait folders.
Creates gfx/portraits/64 and gfx/portraits/256 PNGs.
"""
import sys
from pathlib import Path

SRC = Path('gfx/art/private_assets')
DST_BASE = Path('gfx/portraits')
SIZES = [64, 256]

if not SRC.exists():
    print('Source directory not found:', SRC)
    sys.exit(1)

try:
    from PIL import Image
except Exception:
    print('Pillow not found; installing via pip...')
    import subprocess
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pillow'])
    from PIL import Image

DST_BASE.mkdir(parents=True, exist_ok=True)
for size in SIZES:
    (DST_BASE / str(size)).mkdir(parents=True, exist_ok=True)

processed = []
for p in sorted(SRC.glob('*')):
    if not p.is_file():
        continue
    try:
        im = Image.open(p).convert('RGBA')
        for size in SIZES:
            outp = DST_BASE / str(size) / (p.stem + '.png')
            # Resize while keeping aspect ratio, then center on transparent square
            im2 = im.copy()
            im2.thumbnail((size, size), Image.LANCZOS)
            bg = Image.new('RGBA', (size, size), (0, 0, 0, 0))
            w, h = im2.size
            bg.paste(im2, ((size - w) // 2, (size - h) // 2), im2)
            bg.save(outp)
        processed.append(p.name)
    except Exception as e:
        print('Failed to process', p, e, file=sys.stderr)

print('Processed', len(processed), 'images')
for n in processed:
    print(' -', n)
