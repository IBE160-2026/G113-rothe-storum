# Street drawings

The 8 SVG line drawings behind the Arrival fact card, one per destination
(`{destId}.svg`, referenced by `streetDrawing` in `content/destinations.json`).
EXPERIENCE.md → Content Assets → "Street drawing"; issue #106, Story 2.3.

|                 |                                                                                             |
| --------------- | ------------------------------------------------------------------------------------------- |
| Author          | Claude (AI), Claude Code (Opus 5.5) on Christian's instruction, 2026-11-28                  |
| Licence         | CC0 1.0 (AI-generated; any rights waived by the Worldbound team), as for the sight drawings |
| Style reference | The Paris street `ill-paris` in mockup F2 (`screens-core.html`)                             |
| NFR-8 review    | Christian, before merge (no people, no stereotypes, no landmark clichés)                    |

## NFR-8 review

**2026-11-29, Christian: not approved.** The drawings contain no people,
stereotypes or landmark clichés, but they are too simple and too far from the
quality of the sight drawings. They are to be redrawn the same way as the
Polaroids: after a reference photo from Wikimedia Commons, with the shared
`tools/sight-drawings/lib.py` (depth layers, hatching, line weights), and
credited per drawing (AD-7). Christian approved the eight reference photos the
same day. A new NFR-8 review follows when the redrawn files are in this PR.

## How they were made

Claude wrote the script [`tools/street-drawings/streets.py`](../../../tools/street-drawings/), which draws
the 8 files from line primitives (house fronts, windows, doors, railings, bikes
and so on). Each file is plain line art:

- `viewBox="0 0 375 520"`, transparent background, no filled areas.
- Strokes in `currentColor`, with the same theme `<style>` block as the sight
  drawings as the first child (the copy of `--color-ink`, light and dark).
- No `<text>`, `<script>`, `<image>`, `<use>`, `<foreignObject>` or remote
  references.
- The street sits in the top part (ground line at y = 250), with empty sky
  above, so it shows above the sheet.

`ArrivalSheet` uses the file as a CSS mask filled with `--color-ink`, so only
the strokes' shape counts and the drawing follows the theme.
`tests/content/content.test.ts` checks the file set and these rules.

## Subjects

Ordinary streets, no landmarks:

- `copenhagen.svg`: gabled town houses on a cobbled street, parked bikes
- `paris.svg`: mansard roofs with dormers, balconies, a café awning and terrace
- `london.svg`: a brick terrace with sash windows, area railings and a bin
- `rome.svg`: a narrow lane of shuttered houses, a washing line, plant pots, a scooter
- `istanbul.svg`: wooden houses with bay windows on a sloping street, a sleeping cat
- `new-york.svg`: brownstones with stoops and fire escapes, a hydrant, a street tree
- `tokyo.svg`: a residential lane with overhead wires, a vending machine and a bike
- `sydney.svg`: terrace houses with iron-lace verandas
