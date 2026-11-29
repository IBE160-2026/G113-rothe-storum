# Release readiness — core (Epics 1–4)

**As of 2026-11-29 15:00**, `main` = `42ede8b`. Compiled by Claude Code for Thomas from GitHub (PR states, reviews, CI) and a scratch trial integration that was not pushed. To be updated as PRs merge. Code freeze: Sunday 13 December; submission: Tuesday 15 December (sprint plan). **Planned human playtest:** 3–5 December (#109).

## What a player can do today

| Part of the game | On `main` | Only on a PR branch |
|---|---|---|
| Start, intro, New journey | ✅ | — |
| Map, route sheet, travel, arrival card | ✅ (no street drawing behind the arrival card) | street drawings: #112 |
| City day, Day complete, earning stamps | ❌ | #91 (2.4) |
| Passport and album | ❌ | #124 (2.5) |
| Call home, Can't-continue | ❌ | #114 (3.2) |
| Journey summary | ❌ (the temporary end screen of 1.7) | #101 (3.3) |
| Goal reached | ❌: stamps can only be earned on a city day | #91 |
| New journey after the end | ✅ | — |

**`main` is not yet a complete game.** A trial integration of every open PR plays the whole core (see below), but that is not `main`.

## Stories

| Story | State | Where | Waiting for |
|---|---|---|---|
| 1.1–1.7, 2.1, 2.2, 3.1, 4.1 | ✅ merged | `main` | — |
| 2.3 Arrival card | ✅ merged (#83); street drawings ready, Thomas's visual review requested | #112 (Christian) | Thomas's review of #112 |
| 2.4 City day and Day complete | 🟡 draft. All 7 of Christian's review findings answered (`450071c`, `229a1b2`, `451e4f6`, `8c11fff`), plus Day complete at 200 % (`b2b0d5e`) | #91 (Thomas) | #111 and #101 merged → merge `main`, `daysUsedAfter`, the `App.tsx` merge (all tested in scratch) → ready |
| 2.5 Passport and album | 🟡 draft, functionally complete; copy approval (#120), #121–#123 | #124 (Christian, on #91) | #91 and #114 merged; Thomas: #120, #121 |
| 3.2 Call home and Can't-continue | 🟡 draft, functionally complete; D1 (#115), copy (#116, #117), manual checks (#118) | #114 (Christian, on #101) | #101 and #91 merged; Thomas: #115, #116 |
| 3.3 Journey summary | 🟡 ready, Thomas's review requested | #101 (Christian) | Thomas's review |
| #92 `daysUsedAfter` (rules, for 2.4) | 🟡 ready, Thomas's review requested | #111 (Christian) | Thomas's review |
| 4.2 E2e tests | 🟡 draft. Christian's findings 1–9 fixed (`b479818`, `a759122`, `f377ac0`); CI e2e **40/40** incl. WebKit journeys; ready for 3.3, 3.2 and 2.5 (patches tested in scratch) | #95 (Thomas, on #91) | #91; then the summary, Call home and Can't-continue expectations |
| 4.3 Accessibility pass | 🟡 #96, #98, #99, #103, #107, #110 merged; #127 (route sheet × and chips at 200 %) **approved**; #105 titles (findings fixed, `6824ad8`) | #127, #105 (Thomas) | merge #127; #105 after #91 and #101 |
| 4.4 Playtest | 🟡 plan, counting rules, consent and privacy, report template, revised after Christian's review (`f74fcd4`). **No human playtest has been run** | #109 (Thomas, draft) | 2.4, 3.3 and **3.2** on `main`; both confirm the counting rules |
| 4.5 README and repository | 🟡 this checklist; README checked from a fresh clone on 2026-11-28 (no README or code change on `main` since, except #110) | #102 (Thomas, draft) | the final check after the last merge |
| Process #104 | 🟡 ready, Thomas's review requested | #108 (Christian) | Thomas's review |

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

1. **#108** → **#111** → **#101** (Thomas's reviews), **#112** (Thomas's visual review), **#127** (approved).
2. **#91**: Thomas merges `main`, switches to `daysUsedAfter` and resolves `App.tsx` with the summary (all tested), then asks for review.
3. **#105**: retarget to `main`, and the summary title moves to `JourneySummary` (tested).
4. **#114**: Christian merges `main` (handoff on #114).
5. **#124**: Christian merges `main` (handoff on #114 and #124).
6. **#95**: Thomas adds the summary, Can't-continue and UJ-2 expectations (tested), then asks for review. Last, so its CI job checks the whole game on `main`.
7. **#109** and **#102**: last.

## Steps to a playable build for the playtest

1. Merge steps 1–6 above.
2. On `main`: `npm ci && npm test && npm run build && PW_CHANNEL=chrome npm run test:e2e`. All green, and CI green on the merge commit.
3. Freeze the commit. Run `npm run preview -- --host --port 4173 --strictPort` and open it from one phone the day before (#109).
4. Rerun the balance test on that commit (the command is in #109).

## Tests and results (2026-11-29)

| Where | Lint, types | Unit | Build | E2e |
|---|---|---|---|---|
| `main` (fresh clone, 2026-11-28) | ok | 494 | ok | 15 |
| #91 `b2b0d5e` | ok | 514 | ok | 17 |
| #105 (with #91) | ok | 517 | ok | 17 |
| #95 (with #91) | ok | 516 | ok | 36 local, **40 on CI** (with WebKit) |
| #127 | ok | 494 | ok | 19 |
| #101, #108, #111, #112, #114, #124 (Christian's heads) | ok | 513, 474, 500, 502, 532, 538 | ok | 16, 13, 15, 15, 18, 20 |
| Trial integration of all | ok | 598 | ok | 46 |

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
- **Human decisions still open:**
  - Thomas: reviews of #108, #111, #101, #112; UX decisions #115, #116, #117, #120, #121.
  - Both: the playtest counting rules.
