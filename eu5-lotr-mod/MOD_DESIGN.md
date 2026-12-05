EU5 — Lord of the Rings: The Ages

Overview
--------
This mod is a single continuous Europa Universalis V campaign that spans the entire Tolkien legendarium from the First Age through the end of the Fourth Age (the end of the books). It aims for: high map fidelity, dynamic map changes (sunken provinces like Beleriand and Númenor that look and behave like water), canonical Tolkien years for event timing, verbatim Tolkien names/characters, a curated set of major branching outcomes, and inclusion of fan-created art downloaded into the workspace for private use (per your permission).

User selections captured
- Map fidelity: High (detailed provinces, full legendarium)
- Dynamic map behavior: If a province is sunk it should look and work like water
- Branches: Curated list of major branches (see Branches section)
- Assets: I will search for and download copyrighted fan art into the workspace for private, non-distribution use (you accepted responsibility)
- Names/characters: Tolkien names and characters used verbatim (private fan mod)
- Timeline: Use canonical Tolkien years as event triggers (we will fetch authoritative dates and encode them)

High-level design choices
-------------------------
1) Map approach — layered provinces
- We will implement a layered-province approach: all provinces for all epochs exist in the map at all times, but we will mark provinces as "sunken" when required by events. A sunken province will be switched to ocean/sea terrain, given the appropriate water graphics overlay, have owner/cores removed or adjusted, and receive a permanent "sunken" province modifier preventing construction and converting local supply/terrain behaviours.
- Rationale: Editing map geometry at runtime is typically unsupported; layered provinces with terrain toggles preserve a continuous single-save campaign while producing the required visual & gameplay effects.

2) Province & graphics strategy
- Each province will have a normal tile and an associated sunken overlay texture in gfx/provinces/overlays/sunken/ (we will add placeholders first, then replace with downloaded artwork or CC assets).
- Sinking a province will run a small scripted routine:
  - set province.terrain = sea
  - remove province owner (or set owner to none) and clear cores
  - add province modifier "prov_sunken" (blocks buildings, grants naval-only passage)
  - add overlay graphic and coastal/wave effects (gfx layer)
  - optionally, spawn refugee population events at neighboring provinces

3) Event & scripting model
- Event triggers will use Tolkien canonical dates (e.g., First Age year X) where applicable, or event-driven triggers (e.g., ring found by character, player choices, battle outcomes).
- We'll keep events id-space and files organized by epoch: events/first_age_*.txt, events/second_age_*.txt, events/third_age_*.txt, events/transition_*.txt.
- Major events have both forced-canonical branches (the canonical chain) and player/AI branchable alternatives.

Core game systems (planned)
---------------------------
1) Rings-of-Power system
- Represent the One Ring as a unique object with state: existence (forged / lost / destroyed), bearer (character id / location), and global corruption meter.
- Bearer effects:
  - Strong personal military/stealth/command bonuses, but a slowly increasing "corruption" resource that reduces legitimacy/stability and increases ambitious/intrigue events over time.
  - Special timers: prolonged possession triggers unique temptations and faction-level effects (e.g., factions supporting the bearer gain sway).
- Destruction mechanics: a special scripted event-chain culminating at Mount Doom. Ring destruction triggers large, global effects:
  - Immediate collapse/major morale penalty for Sauron/Mordor forces
  - Removal of corruption effects
  - Triggers alternate restoration & succession events (Aragorn's coronation, restoration of Gondor, Elven departures, etc.)

2) Fellowship quests & questing events
- Major narrative events (e.g., formation of the Fellowship) are scripted as multi-step event chains with time windows and success/failure states. Success lowers corruption and gives global bonuses; failure raises the chance of Sauron's victory branches.

3) Epoch-transition systems
- When major eras conclude (e.g., War of Wrath -> Beleriand sinks; Downfall of Númenor) a transition event will:
  - sink/transform affected provinces
  - create/destroy nations, reassign cores and cultures
  - spawn refugees and long-term modifiers (e.g., "Númenórean diaspora")

Branching decisions (curated list)
---------------------------------
A curated set of major branches will be implemented. Examples (the exact encoded triggers and consequences are described in the event scripts stage):
- Isildur keeps the Ring (Isildur does not relinquish it): Ring remains in the world, powerful corruption propagation, Sauron cannot be fully defeated unless alternate paths succeed.
- Ring destroyed early (someone destroys the Ring before the canonical time): Sauron collapses early, resulting in a radically different geopolitical map.
- Sauron wins the War of the Ring (player choices, failure of Fellowship, or scripted AI victory): Mordor becomes dominant; many nations collapse or become vassals.
- Númenor survives (Downfall averted): Númenórean hegemony persists; different colonization & political map for the Second/Third Ages.
- Beleriand not sunk (First Age branch): The western lands in the First Age remain, altering Northern Westlands geography and providing new nations.
- Additional localized branches: e.g., Angmar not rising, or Dwarrowdelf never falls.

Cultures, religions, units & balance
-----------------------------------
- Culture groups: Elves (Noldor, Sindar, Vanyar), Dwarves (Khazad), Men (Númenóreans / Dúnedain, Rohirrim equivalents, Easterlings, Haradrim), Hobbits, Maiar, Valar (abstracted), Orcs, Easterling subgroups.
- Unit types: Elven-lancers, Númenórean-riders, Gondorian-shieldmen, Rohirric-horse-archers, Orc-hordes. Units will be implemented as new unit-templates where the engine supports it.
- National ideas & decisions: unique national bonuses, e.g. Númenórean seafaring/trade bonuses, Gondor fortification + legitimacy mechanics, Mordor forge/army bonuses, Elven magic/retreat modifiers.

Assets & licensing
------------------
- You gave explicit permission to search for and download copyrighted fan art into the workspace for private use. I will:
  - Download artwork into /workspace/project/eu5-lotr-mod/gfx/art/ and keep an assets-sources.txt file that records source URLs, artist names, and license/permission notes.
  - Never upload or distribute copyrighted artwork without your explicit instruction.
  - Add a credits file that lists the artist and the URL for every copyrighted piece we include.
- For any public release (if you later wish to publish), we will replace copyrighted artworks with CC0/CC-BY assets or commissioned original art unless you confirm release rights.

Implementation phases & timeline (rough)
----------------------------------------
Phase 0 — Scaffolding & design (completed first): 2–4 days
- Create mod skeleton, initial design doc, basic prototypes for sink-province routine, ring object spec, and placeholder assets.

Phase 1 — Core mechanics & map base: 4–8 weeks
- Build the high-fidelity province map (base province data, adjacency, terrain types), implement layered-province mechanics, implement ring and fellowship systems, and script the major Second/Third Age canonical events.
- Deliverable: a playable continuous prototype spanning SA→TA→end with ring mechanics, NPC factions, and sinking of Númenor/Beleriand.

Phase 2 — First Age + expanded branches: 6–12 weeks
- Add First Age map details (Beleriand-era provinces), scripted First Age wars & War of Wrath, and branch outcomes (Beleriand survivals). Expand AI behaviours.

Phase 3 — Polish, assets & balancing: 4–8 weeks
- Add high-quality assets (artist-sourced or CC replacements), localisations, unit art, UI icons, performance tweaks, and broad playtesting.

Total rough estimate for an advanced, high-quality continuous mod: 3–6+ months depending on complexity, art, and testing feedback.

Testing & verification
----------------------
- We'll provide step-by-step instructions for installing and enabling the mod in a local EU5 install, and will include a set of benchmark saves to exercise epoch transitions.
- Automated smoke tests: verify event triggers fire at selected canonical dates and that sinking routine toggles terrain & graphics.

Deliverables for the initial sprint (next actions)
-------------------------------------------------
1) Mod skeleton (folder structure, descriptor, placeholders) — created now.
2) MOD_DESIGN.md (this document) — created now.
3) Initial event stubs: sink_province routine, ring forging & destruction stubs, Last Alliance & Númenor downfall events (prototype events file).
4) Placeholder art set and assets-sources.txt file to be filled as I download assets.

Open questions / decisions for you
---------------------------------
1) Art preferences: preferred art styles or resolution targets? (portraits 512x512 vs 1024x1024, map textures 8k vs 4k)
2) Any artists to explicitly include or avoid? (I will always record artist credits in assets-sources.txt)
3) Do you want the mod to ship with the copyrighted fan art present in the initial workspace, or do you prefer we import copyrighted art only into a separate "private_assets" folder to make it obvious what is copyrighted? (I recommend the separate folder.)
4) Testing: do you have EU5 installed and available to test game builds, or should I prepare the mod and leave testing instructions for you?

Next immediate step (I will do now if you confirm)
- Create files in the workspace (skeleton already created).
- Add an initial events stub and assets-sources.txt.
- If you want, begin crawling and downloading fan art into /gfx/art/ per your permission. Please confirm whether to start the automated art crawl now and confirm the art resolution/style preferences.

Legal note
----------
You gave explicit consent for copyrighted fan art to be downloaded into this workspace for private use. I will keep a strict record of sources and credits. You accept responsibility for any distribution or public sharing of copyrighted material. If at any time you want me to stop downloading copyrighted material or to restrict sources to CC-licensed assets only, tell me and I will stop instantly and revert to CC/placeholder art.

— End of design doc (initial)
