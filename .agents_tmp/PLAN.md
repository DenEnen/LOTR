# 1. OBJECTIVE

Deliver a working prototype of the Europa Universalis V "Lord of the Rings: The Ages" mod in this repository, suitable for local testing in the EU5 launcher. Use the existing prototype files (events, scripted effects, sample provinces, localisation and private art) as the starting point.

# 2. CONTEXT SUMMARY

- A prototype mod exists in the workspace and in branch `eu5-lotr-mod/add-mod` on the remote repository `origin` (DenEnen/LOTR).
- The prototype includes placeholder scripted effects and event stubs. Some scripted calls are pseudo-API and need to be hardened for EU5.
- The user authorized inclusion of private fan art in a private-assets folder for private testing.

# 3. APPROACH OVERVIEW

- Make the plan explicit in this file, commit it to the same branch, and then execute the first implementation batch automatically.
- Prioritise tasks that move the prototype from "files on disk" into an immediately testable mod in the user's EU5 client:
  1. Ensure repository branch `eu5-lotr-mod/add-mod` is checked out here and up-to-date.
  2. Convert the empty/pseudo PLAN.md into actionable tasks (this file).
  3. Harden and implement step-1 changes: fix paths, ensure debug event lotr.9000 is present, and create a small validation script to package the mod and run smoke tests.
  4. Commit and push these changes to the branch.
- Continue iterating automatically on the highest-value items after the initial batch (map conversion, ring-character binding, sink_provinces implementation), committing each small step.

# 4. IMPLEMENTATION STEPS

Batch 1 (run automatically now)
1. Checkout `eu5-lotr-mod/add-mod` in this clone and sync with remote.
2. Replace this PLAN.md with these instructions (done).
3. Run the project's smoke-test to validate events/localisation keys exist and report results.
4. Ensure `events/lotr_debug_start.txt` exists and is included; create it if missing.
5. Create or update a small `validate_mod.sh` script at the repository root that packages the repo into a zip (including private assets) for easy download and local install.
6. Commit and push all Batch 1 changes to `eu5-lotr-mod/add-mod`.

Batch 2 (follow-up, will run after Batch 1 completes and you confirm)
1. Harden `common/scripted_effects/lotr_scripted_effects_impl.txt` by adding a per-province event pattern (lotr.sink_province_<id>) for sample provinces used in epoch events.
2. Add a small test event file `events/lotr_test_sink.txt` that calls the per-province sink events for the sample provinces (1201..1203 and 1301..1303).
3. Expand `map/provinces.csv` with additional sample provinces and ensure referenced province IDs exist.
4. Run smoke tests and package a second, larger ZIP for the user to test in-game.
5. Push changes and update the PR.

# 5. TESTING AND VALIDATION

- The smoke-test (tools/smoke_test.py) should find event IDs and localisation keys; its output will be captured and committed as `logs/smoke_test_batch1.log`.
- The validate_mod.sh script will create `LOTR-prototype-with-private.zip` at the repository root. The user can download and drop it into the EU5 mods folder.
- If the in-game test reveals script syntax errors, gather the log output and iterate on event syntax in small, focused commits.


-- End of automated plan --
