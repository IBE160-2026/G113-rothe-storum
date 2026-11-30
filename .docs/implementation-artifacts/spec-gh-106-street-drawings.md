---
title: 'GH-106 — Street drawings behind the Arrival fact card (Story 2.3)'
type: 'feature'
created: '2026-11-28'
status: 'in-review'
baseline_commit: 'cea538b903f5f68221408e74076fa2ee5c7af790'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/implementation-artifacts/spec-2-3-arrival-fact-card.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The Arrival fact card should sit over a street drawing of the city (EXPERIENCE → Content Assets, "Street drawing"; spec 2.3, dependency 3). The rendering in `ArrivalSheet` is done, but no destination has a `streetDrawing` field and no SVG exists, so the card sits on plain paper and Story 2.3 cannot be closed.

**Approach:** Christian's part of 2.3 (issue #106): add a required `streetDrawing` path to every destination in the schema, type and data, add 8 SVG line drawings in `public/assets/streets/{destId}.svg`, and pass `destination.streetDrawing` from `MapScreen` to `ArrivalSheet`.

**Decisions (Christian, 2026-11-28):**
- The drawings are AI-generated SVGs (Claude), in the style of the Paris street in mockup F2. Christian does the NFR-8 check (clichés, stereotypes) before merge.
- All 8 drawings are in this PR, so the field is required.
- Source and licence go in a short `public/assets/streets/README.md` (author, licence CC0 as for the sights, reviewer). No source/licence fields in the schema.

## Boundaries & Constraints

**Always:** SVG line art, `viewBox="0 0 375 520"`, transparent background, strokes in `currentColor`, the same theme `<style>` block as the sights as the first child. The drawing stays decorative (`aria-hidden`, already in `ArrivalSheet`). No people and no landmark clichés: ordinary streets (EXPERIENCE anti-references, PRD §7). The path is a repo file named after the destination id, never a URL.

**Never:** No changes to `sprint-status.yaml` on this branch (#104/#108); 2.3 goes to done on `main` after merge. No changes to `ArrivalSheet`'s rendering (Thomas's part). No `<text>`, `<script>`, `<image>`, `<use>`, `<foreignObject>` or remote references in the SVGs.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Valid | `streetDrawing: "assets/streets/paris.svg"` on `paris` | Parses | N/A |
| Wrong name | `assets/streets/rome.svg` on `paris`, `.png`, a URL | Content error naming `destinations[i].streetDrawing` | `ContentError`, as for sight images |
| Missing | Destination without the field | Content error | Same |
| Home | `streetDrawing` on `home` | Content error (strict object) | Same |
| Arrival | Trip Bergen → Copenhagen | Card layer has `data-street-drawing="assets/streets/copenhagen.svg"` | N/A |

</frozen-after-approval>

## Code Map

- `src/content/schema.ts:96-115` -- `destinationSchema` (strict). Add `streetDrawing: text` plus a `superRefine` like `sightSchema:153-163` (`assets/streets/${id}.svg`).
- `src/rules/types.ts:23-38` -- `Destination`; add `streetDrawing: string` with a doc comment (the schema `satisfies` it).
- `content/destinations.json` -- add the field to the 8 destinations.
- `tests/fixtures/content/*.json` (6 files) -- add the field to each destination, so the broken fixtures still fail only for their own reason.
- `src/ui/screens/MapScreen.tsx:247-259` -- pass `streetDrawing={destination.streetDrawing}` (`destination` from line 101).
- `src/ui/sheets/ArrivalSheet.tsx:57,65,112-120` and `ArrivalSheet.module.css:17-25` -- reuse, do not change. The SVG is a CSS mask (`contain`, `center top`, height `min(520px, 70vh)`), so only alpha counts and any filled area shows as ink.
- `tests/content/content.test.ts:67-219` -- sight SVG tests (`SIGHTS_DIR`, `SVG_THEME`, file-set and safety checks) to mirror for streets; schema error tests near 553-600.
- `tests/ui/ArrivalFlow.test.tsx` -- `travelToCopenhagen()`, AC1 and AC2 tests; add the drawing assertions here.
- `tests/ui/ArrivalSheet.test.tsx:173-212` -- component test of the prop (exists, keep).
- `.docs/test-report/fr-test-map.md`, `tests/traceability.test.ts` -- FR-5 is not an SM-1 FR, so no row and no `EXPECTED_ROWS` change.
- Style reference: `ill-paris` in `.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/mockups/screens-core.html:392-425`.

## Tasks & Acceptance

**Execution:**
- [x] `src/rules/types.ts`, `src/content/schema.ts` -- add the field and the name rule -- schema half of #106.
- [x] `content/destinations.json`, `tests/fixtures/content/*.json` -- add the data.
- [x] `public/assets/streets/{copenhagen,paris,london,rome,istanbul,new-york,tokyo,sydney}.svg` -- one ordinary street per city (e.g. gabled houses and parked bikes; mansard roofs and a café awning; a terrace with railings; shuttered houses in a lane; wooden bay-window houses on a slope; brownstones with stoops and fire escapes; a lane with overhead wires and a vending machine; terraces with iron-lace verandas). Content in the top part, empty sky, no background.
- [x] `public/assets/streets/README.md` -- author, licence, how they were made, NFR-8 reviewer.
- [x] `src/ui/screens/MapScreen.tsx` -- pass the prop.
- [x] `tests/content/content.test.ts` -- real content: every destination's path, exactly 8 SVG files matching the ids; each SVG: 375 × 520 viewBox, theme block first, `currentColor`, only `none`/`currentColor` fills, no full-size rect, none of the forbidden elements or remote refs. Schema: wrong id, wrong extension, URL, missing, on home.
- [x] `tests/ui/ArrivalFlow.test.tsx` -- after Bergen → Copenhagen, and in "About Copenhagen", the layer's `data-street-drawing` equals Copenhagen's path.

**Acceptance Criteria:**
- Given any destination, when the content loads, then it has a `streetDrawing` that names an existing SVG for its own id.
- Given a trip to a destination, when the Arrival card opens (arrival or read mode), then that destination's drawing is behind it.
- Given light and dark themes, when the card is shown at 375 × 812 in Chrome, then the strokes follow the theme's ink and the text stays readable.

## Implementation Notes

- Workspace: all edits and commands run in the git worktree `/Users/christianstorum/Rammeverket/Worldbound-gh-106` (branch `gh-106-street-drawings`). The main folder `/Users/christianstorum/Rammeverket/Worldbound` is shared with other sessions: never edit, checkout, reset or stash there. No commits, pushes or GitHub writes (the user approves those). Do not touch `sprint-status.yaml`.
- Step 1 deviation: `epic-2-context.md` is older than some planning files (`epics.md`, `EXPERIENCE.md`, 2026-11-28), but it was not recompiled: the changes are for other stories, and the sources this work needs (EXPERIENCE "Street drawing" row, spec 2.3, PRD NFR-8) were read directly. Recompiling would add an unrelated diff to this PR.
- Implemented by a Claude Code subagent from this spec; the diff was then read and checked against every task and matrix row by the main session.
- The ArrivalSheet mask shows only the top of the layer above the sheet, so the ground line was moved from y = 330 to y = 250 after the first browser check (only rooftops showed).
- Three existing duplicate-id tests now also set `streetDrawing` to match the new id, so the new name rule does not fire first; no assertion was removed.
- The first SVGs were drawn by `tools/street-drawings/streets.py` (moved from the session scratchpad in review pass 1). It was replaced on 2026-11-29 by one script per street (see the Spec Change Log).
- Verified by the main session (Node, macOS, Chrome): `npm run lint` exit 0; `vitest run` 502/502; `npm run build` ok; screenshots at 375 × 812 of the arrival card and "About Copenhagen" in light and dark (layer ink `rgb(10, 24, 38)` / `rgb(244, 239, 225)`); contact sheet of all 8 drawings checked by eye (no people, no landmarks). The subagent also reported e2e 15/15 and a mutation check (no prop in MapScreen → 2 ArrivalFlow assertions fail).
- Review pass 1 patches (triage rows 1-10): generator script moved to `tools/street-drawings/` (with README; regenerates the 8 SVGs byte-identically), root README (adding-a-destination step and credits), streets README (script link, NFR-8 outcome line), stricter street SVG tests (all strokes currentColor, no shape outside the `fill="none"` group, file set drops only dotfiles and README.md, exact required-field message), token comment (24 files). Each new SVG check was mutation-tested by the subagent (1 failing test per break).
- Final verification by the main session after the patches (Node 24, macOS, Chrome channel): `npm run lint` exit 0; `vitest run` 502/502 twice; `npm run build` ok; `PW_CHANNEL=chrome npx playwright test` 15/15; mutation check: `streetDrawing` prop removed from `MapScreen` → 2 ArrivalFlow tests fail, restored → 4/4 pass. 375 × 667 arrival card checked (only rooftops show, deferred, triage row 11).

## Spec Change Log

- **2026-11-29, NFR-8 review: not approved (Christian).** The first drawings had no people, stereotypes or landmark clichés, but were too simple next to the sight drawings. Christian asked for them to be redrawn the same way as the Polaroids, chose to keep the work in PR #112, and approved one reference photo per city on Wikimedia Commons (Magstræde, Rue des Immeubles-Industriels, Lancaster Mews, Via della Scala, Balat houses, Lower Bushwick Ave, Kagurazaka, McElhone Street). What changed:
  - `tools/sight-drawings/lib.py`: `D(width, height, scale)` and `save(d, name, out)`. The defaults keep 800 × 600 and `public/assets/sights/`, and all 16 sight SVGs regenerate byte-identically.
  - `tools/street-drawings/`: `streets.py` is removed. `streetlib.py` (photo-to-canvas mapping, one-point perspective, cobblestones) and one script per street, each naming its photo on the first line. People, lettering, number plates and flags are left out.
  - The drawings now use `<mask>` occluders like the sight drawings. The street SVG test allows fills only inside `<mask>` (white or black), keeps "no visible fill" outside, requires every shape to sit in a `fill="none"`/`currentColor` group, and allows only `url(#m…)` references. Both new rules were mutation-checked (a visible fill and a remote `url()` each fail the test).
  - Credits (AD-7): `streetSource`, `streetAuthor` and `streetLicence` on every destination (type, schema, data, fixtures), with a test that the script's first line names the same photo. Five drawings are CC BY-SA 4.0 and three (Rome, New York, Tokyo, after public-domain or CC0 photos) are CC0 1.0. The PR comment of 2026-11-29 said six and two, from before the Tokyo photo was swapped for a CC0 one. The streets README has the credits table, and the root README points to it.
  - A new NFR-8 review by Christian and a new review by Thomas follow before merge.

- **2026-11-29 – 2026-11-30, famous streets (Christian).** Christian decided that the street drawings should show each city's best-known streets and landmarks. His reason: players must feel that they really are in the city they have arrived in, and with the original "ordinary streets, no landmark clichés" rule the eight drawings became fairly similar streets. This supersedes the "no landmark clichés" boundary above for this asset (the frozen intent is kept as written; this entry records the renegotiation). New reference photos for all eight cities (see the credits table in `public/assets/streets/README.md`). Over five review rounds Claude and review subagents redrew the streets in one-point perspective, and Christian gave corrections city by city; the rounds, rejected ideas and errors found (the Turkish flag's crescent and star) are in [`gh-106-process/`](gh-106-process/README.md). Lettering is allowed on two props (the London fingerpost, the Copenhagen cargo bike) as stroked letters; the content test's ban on `<text>` is unchanged. Copenhagen's drawing licence is corrected to CC BY-SA 4.0 (its photo is CC BY 2.0). Six drawings are now CC BY-SA 4.0 and two (London, Tokyo) CC0 1.0. Verified on the branch after merging `main` (2026-11-30): lint clean, 555/555 unit tests, build, 41/41 e2e. Christian approved the new NFR-8 review on 2026-11-30 (in the streets README). A re-review by Thomas follows before merge.

## Review Triage Log

Pass 1 (Blind Hunter, Edge Case Hunter, Verification Gap; all three layers ran).

| # | Finding | Verdict | Evidence | Route |
|---|---|---|---|---|
| 1 | Generator script left outside the repo (BH) | medium | `tools/sight-drawings/` is the convention; scratchpad script regenerates the 8 SVGs byte-identically | patch: `tools/street-drawings/` |
| 2 | Root README "Adding a destination" lacks `streetDrawing` and the SVG step (BH) | medium | README.md:76-83 lists steps 1-5 without either; following it now fails `npm test` | patch |
| 3 | Root README credits cover only sights (BH) | low | README.md:85-90 | patch (one paragraph) |
| 4 | Fill check misses a shape outside the `fill="none"` group (BH, ECH) | medium | test reads only explicit `fill=`; SVG default fill is black and would show as an ink blob in the mask | patch |
| 5 | `currentColor` check is "contains", not "all" (BH) | low | `toContain` passes with other hard-coded strokes; today all 8 strokes are currentColor | patch (direct correction) |
| 6 | File-set filter `.svg` misses `.SVG` or stray files (ECH) | low | filter differs from the sights test, which drops only dotfiles | patch |
| 7 | "Missing" row asserts empty message (BH) | low | expected text `""` matches any problem on that path | patch |
| 8 | Stale "16 files" comment in token test (VG) | low | 8 street SVGs now carry the same block | patch |
| 9 | Spec Verification lists e2e/mutation not run by main session (BH) | medium | Implementation Notes said "subagent reported" | patch: main session reruns both |
| 10 | NFR-8 result has nowhere to be recorded (BH) | low | streets README says only "before merge" | patch: outcome line |
| 11 | Short (375 × 667) and wide viewports show little of the drawing (ECH, BH) | medium | checked: at 667 the sheet starts at y = 111, only rooftops show; caused by the sheet height in `ArrivalSheet` (pre-existing layout, Thomas's part), not the assets | defer |
| 12 | Full-size closed path as background passes the rect check (BH, ECH) | low | needs geometry parsing to catch; no such path exists; rare in everyday work | reject |
| 13 | Shapes run off the canvas (Copenhagen x 392, London 376, NY door 378) and NY doors cross 3 px into the next house (BH) | low | row continuing past the edge is intentional; 3 px overlap is cosmetic | reject; listed for Christian's eye check |
| 14 | Foreground strokes run through façade lines (lamp, trees, cat, wires) (BH) | low | line-art style with no occlusion; cosmetic; fix needs masks in the script | reject; listed for Christian's eye check |
| 15 | Spec Change Log empty although the ground line moved (BH) | false | the Change Log is for review loopbacks only; the move is in Implementation Notes | reject |
| 16 | ArrivalFlow: duplicate assertion, Copenhagen only (BH) | low | the two lines assert the same value; a hard-coded value would need a deliberate wrong edit to `MapScreen` | reject |
| 17 | `card.parentElement` breaks silently on a wrapper (BH) | false | a wrapper makes the helper return `null`, which fails the assertions loudly | reject |
| 18 | `superRefine` path rule duplicated in two schemas (BH) | low | two uses only; a helper adds surface for no named caller | reject |
| 19 | README in `public/` ships in the build (VG, BH) | low | follows the approved decision (frozen intent) | reject; raised with Christian |

## Verification

**Commands:**
- `npm run lint` -- exit 0
- `npm test` -- all pass, twice
- `npm run build` -- ok
- `PW_CHANNEL=chrome npm run test:e2e` -- all pass

**Manual checks:**
- Chrome at 375 × 812, light and dark: arrival card after Bergen → Copenhagen, plus each of the 8 drawings checked by eye for people, landmarks and readability. Mutation check: drop the prop in `MapScreen` → the ArrivalFlow test fails.
