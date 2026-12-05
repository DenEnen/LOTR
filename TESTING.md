Quick testing instructions (EU5)

1) Install the mod
   - Unzip eu5-lotr-mod-with-private-YYYYMMDD.zip into your EU5 mod folder or the game's mod directory.
   - Alternatively, copy the repository folder into your EU5 mod folder and enable the mod in the launcher.

2) Enable console & debug (standard Paradox tools)
   - Start EU5 with console enabled (check Paradox/EU5 docs for your platform).
   - In-game open console and use commands below.

3) Quick debug events (in the game console):
   - Show debug setup (immediate destruct): event lotr.9000
     * A ready-made debug event that sets ring flags and runs the destruction scripted effect.

   - Assign the Ring to Mordor (test assign): event lotr.9010
     * This triggers the assign event (lotr.assign_ring who = MOR province = 1001).

   - Manually assign the Ring to another country:
     * trigger_event = { id = lotr.assign_ring who = TAG province = <provID> }
     * Replace TAG with the 3-letter country tag (e.g., GON for Gondor, MOR for Mordor).

   - Destroy the Ring (manually):
     * trigger_event = { id = lotr.destroy_ring who = TAG }
     * The destroy event removes modifiers and grants Age of Men benefit to the responsible country.

   - Test sinking a province:
     * event lotr.sink_1201 (or lotr.sink_1202 ... lotr.sink_1304)
     * The event applies a "prov_sunken" province modifier that marks it as sea-like.

4) What to watch for
   - Check the in-game messages for the event titles and descriptions added by localisation.
   - Verify that the target country's modifiers include "lotr_ring_holder_bonus" and "ring_corruption".
   - For sunken provinces, confirm buildings are non-functional and the province behaves like sea in trade/units.

5) Logs and debugging
   - If you hit a script error, copy the exact error message and share it with me so I can patch the script syntax.
   - I keep smoke-test logs in logs/*.log in the repository; they show events/localisation detection results.

If you prefer, I will continue implementing the next batch of features now: expand the province dataset, add portrait mapping and integration, and implement recurring corruption ticks. Otherwise run a quick test and send any errors you find.
