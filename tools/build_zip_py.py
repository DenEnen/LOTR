#!/usr/bin/env python3
"""
build_zip_py.py
Create a zip of the eu5-lotr-mod folder. By default excludes private assets.
Usage:
  python3 tools/build_zip_py.py            # creates eu5-lotr-mod-YYYYMMDD.zip (excludes private)
  python3 tools/build_zip_py.py --include-private  # includes private assets
"""
import os
import zipfile
import argparse
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MOD_DIR = os.path.join(ROOT, 'eu5-lotr-mod')

parser = argparse.ArgumentParser()
parser.add_argument('--include-private', action='store_true', help='Include gfx/art/private_assets in the zip')
args = parser.parse_args()

date_tag = datetime.utcnow().strftime('%Y%m%d')
zip_name = f'eu5-lotr-mod-{"with-private-" if args.include_private else ""}{date_tag}.zip'
zip_path = os.path.join(ROOT, zip_name)

print(f"Creating {zip_path} (include_private={args.include_private})")

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    for dirpath, dirnames, filenames in os.walk(MOD_DIR):
        rel_dir = os.path.relpath(dirpath, ROOT)
        # Skip private assets unless requested
        if not args.include_private and 'gfx' in rel_dir and 'private_assets' in rel_dir:
            continue
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            arcname = os.path.relpath(full, ROOT)
            zf.write(full, arcname)

print('Zip created:', zip_path)
