#!/usr/bin/env bash
set -e
echo "Validating mod scripts using tools/validate_scripts.py..."
python3 tools/validate_scripts.py

echo "Packaging mod (including private assets) using tools/build_zip_py.py..."
python3 tools/build_zip_py.py --include-private
ZIP=$(ls -1t eu5-lotr-mod-with-private-*.zip 2>/dev/null | head -n1 || true)
if [ -n "$ZIP" ]; then
  echo "Created: $ZIP"
else
  echo "No zip created. Check tools/build_zip_py.py output."
fi
