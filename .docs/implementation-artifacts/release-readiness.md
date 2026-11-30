# Release readiness — core (Epics 1–4)

**As of 2026-11-30 20:00**, `main` = `2ab98b8`. Compiled by Claude Code for Thomas from GitHub (PR states, reviews, CI) and scratch runs (not pushed). This is a snapshot; it is brought up to date once more right before #102 is merged. Code freeze: Sunday 13 December; submission: Tuesday 15 December. **Planned human playtest:** after #114 is on `main` (#109, #131).

## What a player can do today

| Part of the game | On `main` | Only on a PR branch |
|---|---|---|
| Start, intro, New journey | ✅ | — |
| Map, route sheet, travel, arrival card | ✅ (no street drawing behind the arrival card) | street drawings: #112 |
| City day, Day complete, earning stamps | ✅ (#91) | — |
| Passport and album | ❌ | #124 (2.5) |
| Call home, Can't-continue | ❌ | #114 (3.2) |
| Journey summary | ✅ (#101, merged 29.11) | — |
| Goal reached | ✅ (UJ-1 to the summary in e2e on CI) | — |
| New journey after the end | ✅ (from the summary and its reduced menu) | — |

**`main` plays a whole journey** (start → travel → city days → stamps → home → Journey summary → new journey), but a player who runs out of money is stuck without Call home (#114), and there is no Passport or album (#124). A trial integration with both plays the whole core (see below), but that is not `main`.

## Stories

| Story | State | Where | Waiting for |
|---|---|---|---|
| 1.1–1.7, 2.1, 2.2, 2.4, 3.1, 3.3, 4.1, 4.2, 4.4 (plan); #92 (`daysUsedAfter`), #104 (process) | ✅ merged | `main` (#101, #108, #111, #127, #91, #95, #105, #109 on 29.11) | — |
| 2.3 Arrival card | ✅ merged (#83); the redrawn street drawings (#112, `af68219`): **changes requested** by Thomas for WebKit performance (about 320 `<mask>` per SVG, 113–381 KB each; UJ-1 in WebKit 14.7 s on `main` → timeout at 60 s) | #112 (Christian) | drawings without masks (or raster), WebKit job green at normal times; then the UX decision on the landmark deviation |
| 2.5 Passport and album | 🟢 reviewed on `5e85824` (571/571, e2e 44/44, CI green, Passport fine at 320 px / 200 %); approval recommended | #124 (Christian) | #114 merged, then `main` merged in (conflicts in `App.tsx`, `MapScreen.tsx`, FR map; resolutions on #114); Thomas: #120, #121, #122 |
| 3.2 Call home and Can't-continue | 🟢 **approved** on `3c828be` (30.11; incl. the Can't-continue headline fix at 200 %, D1 confirmed in #115); CI green | #114 (Christian) | Christian's merge |
| 4.3 Accessibility pass | ✅ #96, #98, #99, #103, #107, #110, #127, #105 merged; open: the Passport's title with #124, Can't-continue's headline at 200 % in #114 | `main` | #114, #124 |
| 4.4 Playtest | 🟡 plan, counting rules and report template merged (#109); Christian confirmed the counting rules, Thomas ticks them in the template. **No human playtest has been run** | `main` | #114 on `main`; five players, 3–5 December |
| 4.5 README and repository | 🟡 README points from Christian's reviews done; fresh-clone check of `main` on 29.11 | #102 (Thomas, draft) | the last update of this file before merge; a run by someone outside the team |

## Trial integration of everything (2026-11-29, scratch, not pushed)

`main` (`9418196`) + #108 + #111 + #112 + #101 + #91 (`b2b0d5e`) + #105 + #95 + #114 (`0438ba8`) + #124 (`a4bf517`) + #127, with the conflicts resolved as in the handoff on #114:
- lint and typecheck clean, `npm test` **598/598**, build ok
- `PW_CHANNEL=chrome npx playwright test` **46/46** (local Chrome)

**Played through the real UI** (e2e, 375 × 812, also at 1280 × 800 for the journeys):
- travel and arrival;
- City day with sights and spending;
- stamps, Passport and album;
- Call home (offered, Not now, confirmed);
- Can't-continue (out of days, stranded);
- goal reached (UJ-1 with the full summary);
- home early;
- out of days;
- out of money in Rome (UJ-2 through Call home to "Almost there.", 3 stamps, 17 days, €20, "Called home");
- New journey after the end;
- browser Back, Esc, ×, scrim and keyboard only.

**Conflicts found:**
- **The real ones:** `App.tsx` (#91 with #101, then #114, then #124), `MapScreen.tsx`, `MenuSheet.tsx`, `copy.ts`.
- **Silent ones, caught by `tsc` and the tests:**
  - `Icon.tsx` defines `compass` and `info` twice (#101 and #124);
  - `EXPECTED_ROWS` needs FR-1 9, FR-8 12 and FR-9 7;
  - one test in #124 expects no menu after the end, against 3.3 D5;
  - four tests in #95 expect the temporary end screen.

None of these is a product defect.

**Accessibility of the new screens at 320 px with 200 % text** (light and dark):
- Call home, the summary, the reduced menu and Passport (both tabs): no sideways scroll.
- Can't-continue: the headline is 326 px of 320 (#114, Christian).
- Day complete: fixed in #91 (`b2b0d5e`).
- Route sheet and chips: fixed in #127.

## Recommended merge order

1. **#114** (3.2): Christian merges `main` and `e2e-for-3-2` (handoff on #114). After it, UJ-2 runs to the end on CI and the playtest can start.
2. **#124** (2.5): Christian merges `main` (handoff on #114 and #124); the Passport gets its title (#105 pattern).
3. **#112** when the new drawings are reviewed.
4. **#102** last, with this file brought up to date.

## Steps to a playable build for the playtest

1. Merge #114 (needed: Call home) and, if ready, #124.
2. On `main`: `npm ci && npm test && npm run build && PW_CHANNEL=chrome npm run test:e2e`. All green, and CI green on the merge commit.
3. Freeze the commit. Run `npm run preview -- --host --port 4173 --strictPort` and open it from one phone the day before (#109).
4. Rerun the balance test on that commit (the command is in #109).

## Tests and results (2026-11-29)

| Where | Lint, types | Unit | Build | E2e |
|---|---|---|---|---|
| `main` `d0201cb` (fresh clone, README only, 75 s) | ok | 519 | ok | 20 |
| `main` `0be3f31` (#91, #95, #105, #109 in) | CI green | — | ok | CI e2e job green (Chromium + WebKit) |
| #91 `af49f3c` | ok | 539 | ok | 22; CI green |
| #105 `79d135a` | ok | 542 | ok | 22; CI green |
| #95 `fc33ad3` | ok | 541 | ok | 41 local; **45 on CI** (with WebKit) |
| #114, #124 (Christian's heads, 28.11) | ok | 532, 538 | ok | 18, 20 |
| Trial integration of all (scratch, 29.11 afternoon) | ok | 598 | ok | 46 |

**Flaky once:** `tests/rules/callHome.test.ts` ("query and apply agree") timed out once under full load and passed alone (22/22). This is the same pattern as the earlier `travelPreview` timeout. Reported to Christian.

## Known limitations

- **Not tested:** Firefox; Safari on a real iPhone (WebKit runs on Linux in CI only); a screen reader by a person (VoiceOver); the README by someone outside the team.
- **At 320 px with 200 % text** some long words are broken inside a word (`overflow-wrap`, #110): "Da y" in the day chip, "COPENH AGEN" on a Polaroid. They stay readable, with no sideways scroll. The day chip is left until #124 is merged, to avoid a conflict.
- **Open UX questions:**
  - Day complete is skipped when a city day ends the journey (spec 2.4);
  - there is no copy for "you already picked 2 sights";
  - "Money's tight" is not built.
- **Not in scope:** Epics 5–7.

## AI contribution and human review

- Code, tests and documents on Thomas's branches were written by Claude Code (Opus 5.5) on Thomas's instructions, and on Christian's branches by Claude Code on Christian's.
- Every PR is reviewed by the other person before merge. Reviews written with AI help say so; a formal approval names who decided.
- Every test result in this file was run by Claude, not by a person. No human playtest has been run.
- **Formal reviews by Thomas on 30.11** (technical check by Claude Code, decision by Thomas): APPROVE #114 `3c828be`, #128 `d87f2e2`, #129 `2549c11`, #131 `402d9b5`; REQUEST_CHANGES #112 `af68219` (WebKit performance). #124 `5e85824`: reviewed, approval after `main` with #114 is merged in and verified.
- **Proposed UX decisions (Thomas, 30.11, for confirmation):** #120 Passport copy as in the approved spec ("0 to go" as a follow-up); #121 shortened Album fact accepted (full text in the Polaroid sheet); #116 both texts accepted; #122 a follow-up visual defect, not a playtest blocker; #117 the 1-day screen-reader label must be fixed before delivery; #52 no change to the illustration strategy before the playtest.
- **Decisions still open:** Thomas: Decisions O and P (#130; recommendation: accept, both match the sources), the landmark deviation in #112; both: the playtest counting rules and the Norwegian wording ticked in the report template.
