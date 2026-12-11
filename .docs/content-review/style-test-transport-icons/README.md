# Style test: transport icons (plane, train, bus)

Final-week plan, Monday 7 December 2026: "Style test with the 3 transport icons". Story 5.3 (transport icons, FR-15/FR-25 UI) uses the result; it also sets the line style for the Story 5.2 pictures. Nothing here is wired into the game yet.

## Decision

**Chosen by Christian Storum (2026-12-07): "Original stamps, refreshed — final"** ([final/sheet.png](final/sheet.png), close-up [final/closeup.png](final/closeup.png)).

- **Small variant** (`plane.svg`, `train.svg`, `bus.svg`): 16–22 px, the route rows and the arrival pill. Fine line, side view, single colour (`currentColor`).
- **Large variant** (`*-large.svg`): 48 px and up, same figures with more detail and a dashed route line like the map routes.
- **Stamp badges** (`stamp-*.svg` 48 px, `stamp-*-large.svg` 72 px): the same ring geometry as the city passport stamps (`src/ui/components/Stamp.tsx`: ring r22, dashed inner ring r17, 12% wash). The 72 px badge adds the mode word BY AIR / BY RAIL / BY ROAD, drawn as paths (no font). Not for use below 72 px with the word.
- **Known differences from the city stamps:** the badges are all one colour (ochre), while the city stamp draws its inner ring and check in ink.

Christian's favourites in round 2 were **Route Marks** (6), **Worldbound native** (1) and **Original stamps, refreshed** (4). The final set takes the stamp geometry from Worldbound native.

**Open for Story 5.3:** a "how you travelled" row of transport stamps (for example on the Journey summary) is not in EXPERIENCE.md yet. It goes into the 5.3 spec and Thomas Rothe's review before it is built.

## How the decision was made

**Round 1** ([round-1/](round-1/)):
- [0-first-attempt.jpg](round-1/0-first-attempt.jpg): Claude's first line icons (A) and stamp badges (B). Christian liked the stamp-badge idea and asked for better and "cooler" versions.
- Three design subagents, one direction each: [transit operators](round-1/1-transit.jpg), [future](round-1/2-future.jpg), [classic](round-1/3-classic.jpg).
- Claude recommended "classic" as the most Worldbound-like. **Christian challenged this**, and Claude agreed it was not supported: Worldbound's design language is fine line drawing, and the classic set was filled silhouettes.

**Round 2** ([round-2/](round-2/)): six design subagents with a shared brief (single colour, 16–22 px readability, stamp badge, light and dark, no real company's logo or livery, and a sentence on why the set belongs in Worldbound):

1. [Worldbound native](round-2/1-worldbound-native.jpg)
2. [Transit operators, sleeker](round-2/2-transit-sleeker.jpg)
3. [Classic, developed](round-2/3-classic-developed.jpg)
4. [Original stamps, refreshed](round-2/4-original-stamps-refreshed.jpg)
5. [Head-On – Arrivals](round-2/5-head-on.jpg) (free direction)
6. [Route Marks](round-2/6-route-marks.jpg) (free direction, starting from "the journey, not just the vehicle")

Claude compared them on five criteria from DESIGN.md: fine line like the polaroids, the stamp's form, the map's dashed routes, readability at 16–22 px, and one view angle for all three. Only set 4 met all five; Claude recommended it with the stamp geometry from set 1, and Christian approved. The same subagent then made the final version.

## AI involvement

Claude Code (Opus 5.5) drew the first attempt, wrote the briefs, ran the design subagents (3 in round 1, 6 in round 2, one of them again for the final version), rendered the comparison sheets and recommended. Each subagent checked its own renders at 16 px, 22 px and stamp size and iterated at least twice. Christian made every choice, rejected one recommendation (round 1, "classic") and set the directions for round 2.
