#!/usr/bin/env bash
set -e
# Simple helper to build a distributable zip of the mod.
# By default this excludes private assets (gfx/art/private_assets).
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
ZIPNAME="eu5-lotr-mod-$(date +%Y%m%d).zip"
echo "Building $ZIPNAME..."
zip -r "$ZIPNAME" eu5-lotr-mod -x "*/private_assets/*" "*/.git/*" "*/.DS_Store"
echo "Built: $ZIPNAME"

# To include private assets, run:
# zip -r eu5-lotr-mod-with-private-assets.zip eu5-lotr-mod
