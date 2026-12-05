AGENTS.md — Mod development memory (auto-generated notes)

Summary (current branch: eu5-lotr-mod/add-mod)
- Purpose: Europa Universalis V total-conversion mod for Tolkien legendarium (First → Fourth Age).
- Current prototype features implemented:
  - Core event system (events/): ring events, epoch transition events, debug helpers, per-province sink events.
  - Scripted effects (common/scripted_effects/): lotr.sink_province, lotr.apply/remove ring modifiers, convenience helpers.
  - Province sample dataset (map/provinces.csv) extended with sample provinces referenced by events.
  - Country modifiers (common/country_modifiers/lotr_country_modifiers.txt) include ring_corruption, lotr_ring_holder_bonus, age_of_men_benefit.
  - Localisation (localisation/english/): added event and modifier strings.
  - Packaging: tools/build_zip_py.py + validate_mod.sh; built /workspace/project/eu5-lotr-mod-with-private-20261205.zip.
  - Portrait conversion helper script: tools/convert_portraits.py (requires Pillow; installation may fail in sandbox).
  - Quick TESTING.md added with in-game instructions and debug commands.

Notes for future development
- Expand the province dataset and add map bitmaps/overlays for high-fidelity geography.
- Implement recurring corruption tick (server-side "yearly" event) using engine on_actions hooks if EU5 exposes them.
- Convert and place portraits into gfx/portraits/<size>/<name>.png for proper EU5 mapping.
- Replace temporary run_scripted_effect calls with robust scripted helpers where appropriate.
- Add automated tests to validate event parameters and localisation completeness.

How to test locally (short):
- Unzip the generated package or copy the repo into EU5 mod folder.
- In-game console: event lotr.9000 (debug) or event lotr.9010 (assign ring to Mordor) and event lotr.sink_1201 (sink test).
- Report any script errors from the EU5 log (scripted error lines) and I will fix them.

This file is maintained by the development agent to record progress and in-repo context for future runs.
