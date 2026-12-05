#!/usr/bin/env python3
"""
Simple smoke-test: scan events for event IDs and verify localisation entries.
Run in repo root: python3 tools/smoke_test.py
"""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
mod_root = root
events_dir = mod_root / 'events'
loc_dir = mod_root / 'localisation' / 'english'

event_id_re = re.compile(r"^\s*(lotr\.[A-Za-z0-9_]+)\s*=\s*\{", re.MULTILINE)
loc_key_re = re.compile(r"^\s*(lotr\.[A-Za-z0-9_]+\.t):", re.MULTILINE)



# Collect event IDs
events = set()
for p in events_dir.glob('*.txt'):
    text = p.read_text(encoding='utf-8')
    for m in event_id_re.finditer(text):
        events.add(m.group(1))

print(f'Found {len(events)} event IDs in {events_dir}')
for e in sorted(events):
    print('  ', e)

# Collect localisation keys
loc_keys = set()
for p in loc_dir.glob('*.yml'):
    text = p.read_text(encoding='utf-8')
    for line in text.splitlines():
        line = line.strip()
        if line.startswith('lotr.'):
            k = line.split(':',1)[0]
            loc_keys.add(k)

print(f'Found {len(loc_keys)} localisation keys in {loc_dir}')
missing = []
for e in events:
    tkey = e + '.t'
    if tkey not in loc_keys:
        missing.append(tkey)

if missing:
    print('\nMissing localisation title keys for events:')
    for m in sorted(missing):
        print('  ', m)
else:
    print('\nAll events have localisation title keys present.')

print('\nSmoke test complete.')
