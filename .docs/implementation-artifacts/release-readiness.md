# Release readiness — core (Epics 1–4)

**As of 2026-11-29 22:30**, `main` = `d0201cb`. Compiled by Claude Code for Thomas from GitHub (PR states, reviews, CI) and a scratch trial integration (not pushed). This is a snapshot; it is brought up to date once more right before #102 is merged, so that the file on `main` describes `main`. Code freeze: Sunday 13 December; submission: Tuesday 15 December. **Planned human playtest:** 3–5 December (#109).

## What a player can do today

| Part of the game | On `main` | Only on a PR branch |
|---|---|---|
| Start, intro, New journey | ✅ | — |
| Map, route sheet, travel, arrival card | ✅ (no street drawing behind the arrival card) | street drawings: #112 |
| City day, Day complete, earning stamps | ❌ | #91 (2.4) |
| Passport and album | ❌ | #124 (2.5) |
| Call home, Can't-continue | ❌ | #114 (3.2) |
| Journey summary | ✅ (#101, merged 29.11) | — |
| Goal reached | ❌: stamps can only be earned on a city day | #91 |
| New journey after the end | ✅ (from the summary and its reduced menu) | — |

**`main` is not yet a complete game:** without #91 no stamp can be earned, so the goal cannot be reached. A trial integration of every open PR plays the whole core (see below), but that is not `main`.

## Stories

| Story | State | Where | Waiting for |
|---|---|---|---|
| 1.1–1.7, 2.1, 2.2, 3.1, 3.3, 4.1; #92 (`daysUsedAfter`), #104 (process) | ✅ merged | `main` (#101, #108, #111 on 29.11) | — |
| 2.3 Arrival card | ✅ merged (#83); street drawings being redrawn after reference photos (Christian's NFR-8 review) | #112 (Christian) | the new drawings, then Thomas's review |
| 2.4 City day and Day complete | 🟢 **ready for review**: `main` with #101 merged in (`af49f3c`), `daysUsedAfter`, all 7 review findings answered; CI green | #91 (Thomas) | Christian's final review |
| 2.5 Passport and album | 🟡 draft, functionally complete | #124 (Christian, on #91) | #91 and #114 merged; Thomas: copy #120, #121 |
| 3.2 Call home and Can't-continue | 🟡 draft, functionally complete | #114 (Christian) | merge `main` (handoff on #114); Thomas: D1 #115, copy #116 |
| 4.2 E2e tests | 🟢 **ready for review**: UJ-1 to the full Journey summary, home early, the 30-day limit, UJ-2 to Rome, keyboard, Back/Esc/×/scrim, dark mode, WebKit on CI (e2e 45/45 on CI); UJ-2 to the end waits for 3.2 | #95 (Thomas, on #91) | #91; UJ-2's end after #114 (tested in scratch) |
| 4.3 Accessibility pass | 🟢 #96, #98, #99, #103, #107, #110, #127 merged; **#105 ready** (titles incl. summary and error screen) | #105 (Thomas, on #91) | #91; Passport title with #124 |
| 4.4 Playtest | 🟢 **ready for review** (docs only); counting rules confirmed by Christian. **No human playtest has been run** | #109 (Thomas) | merge after #95; the playtest itself |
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

1. **#91** (2.4) → **#105** and **#95** (retarget to `main`) → **#109**.
2. **#114** (3.2): Christian merges `main` (handoff on #114). If #95 is already on `main`, Thomas provides the five e2e expectation changes for 3.2 on a branch Christian can merge in.
3. **#124** (2.5): Christian merges `main` (handoff on #114 and #124); the Passport gets its title (#105 pattern).
4. **#112** when the new drawings are reviewed.
5. **#102** last, with this file brought up to date.

## Steps to a playable build for the playtest

1. Merge steps 1–3 above (#91, #105, #95, #109, #114, #124).
2. On `main`: `npm ci && npm test && npm run build && PW_CHANNEL=chrome npm run test:e2e`. All green, and CI green on the merge commit.
3. Freeze the commit. Run `npm run preview -- --host --port 4173 --strictPort` and open it from one phone the day before (#109).
4. Rerun the balance test on that commit (the command is in #109).

## Tests and results (2026-11-29)

| Where | Lint, types | Unit | Build | E2e |
|---|---|---|---|---|
| `main` `d0201cb` (fresh clone, README only, 75 s) | ok | 519 | ok | 20 |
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
- Every PR is reviewed by the other person before merge. Reviews written with AI help say so.
- Every test result in this file was run by Claude, not by a person. No human playtest has been run.
- **Human decisions taken on 29.11:** Thomas approved #108, #111, #101 and #112 (before the redraw); Christian approved #127 and confirmed the playtest counting rules.
- **Human decisions still open:** Thomas: UX decisions #115, #116, #117, #120, #121; Thomas confirms the counting rules in the report template; Christian: the final reviews of #91, #95, #105, #109 and the NFR-8 review of the new street drawings (#112).
