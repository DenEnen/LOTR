Map conversion plan — layered provinces approach

Goal
----
Create a high-fidelity Middle-earth map that supports multiple epochs (First, Second, Third, Fourth Age) while allowing a single continuous campaign. The map must visually and mechanically reflect landmasses that appear/disappear (Beleriand sinks, N\u00famenor drowns) without requiring game-engine map reimports mid-save.

Strategy
--------
1) Layered provinces
   - Create a superset of provinces that covers all epochs. Each historical province gets a unique ID.
   - For provinces that are destroyed or sunk in later epochs, keep the province in the dataset but mark it with a permanent "prov_sunken" modifier when the event fires. The modifier will:
     - Change terrain behaviour (treat as sea)
     - Block buildings and province improvements
     - Show an overlay graphic (waves, submerged ruins) in the map layer if supported

2) Overlays
   - Store overlay textures in gfx/provinces/overlays/sunken/<province_id>.<ext>
   - The event that sinks a province will also add the overlay (if the engine supports runtime overlays).

3) Province adjacency & supply
   - Because provinces remain present (but sink), trade and adjacency must respect "sunken" state. Sunk provinces become naval-only and do not provide supply or land movement.

4) Epoch transitions
   - Events will call the scripted_effect lotr.sink_provinces for each affected province. Where many provinces sink at once, the effect is called repeatedly; the scripted effect handles the per-province work.

Map data sources & next steps
----------------------------
- Build a base vector map of Middle-earth using available open-source mapping (e.g., fan-made SVGs, community shapefiles).
- Convert vector provinces into the EU5/Paradox map bitmap scheme (sea, terrain, province definition CSVs, adjacency files). This is the most time-consuming step and will be done iteratively.
- For prototype purposes we provide a small sample province CSV (map/provinces.csv). The full map will contain thousands of provinces.

Performance & testing
---------------------
- Test the sinking routine on small groups to ensure no save corruption occurs.
- If the engine cannot change overlays at runtime, the alternative is to pre-generate multiple map states and use a save conversion script to map provinces between states at epoch transitions (more complex; last resort).

Credits & assets
----------------
- Place overlay artwork under gfx/provinces/overlays/sunken/ and log sources in assets-sources.txt.

