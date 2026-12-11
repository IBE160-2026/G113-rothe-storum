# Deferred Work

- source_spec: `.docs/implementation-artifacts/spec-1-3-game-state-and-starting-a-journey.md`
  summary: No automated test checks that the shipped entry point `src/main.tsx` wraps `App` in `ErrorBoundary`; removing the wrapper would leave every test green. → Done 2026-11-24 (#29).
  evidence: Verification-gap review of Story 1.3. Vitest tests build their own `<ErrorBoundary><App /></ErrorBoundary>` tree, and the only test through `main.tsx` is the Playwright e2e with valid content. Settling it needs either an exported `Root` component tested in `tests/ui/ErrorBoundary.test.tsx` (changes the entry structure) or an e2e run with invalid content (needs fixture/build plumbing). Candidate for Story 1.5, which reworks the app tree.
- source_spec: `.docs/implementation-artifacts/spec-1-4-travel-and-route-queries.md`
  summary: Update epics.md (Story 1.4 and 3.1) and epic-1-context.md so they say arriving home evaluates the goal from Story 1.4 (Q1 = A), not "ended at home" with goal evaluation in 3.1.
  evidence: Story 1.4 review (blind-hunter); `applyTravel` sets goalReached/goalNotReached on arriving home, but the planning artifacts still describe the old split. Editing them needs the team's approval.

## Deferred from: code review of spec-1-4-travel-and-route-queries (2026-11-22)

- Planning docs do not reflect Q1 = A: `epic-1-context.md:55` and `epics.md:215` still say "ended at home" with goal evaluation in 3.1, and the FR-11 row in the coverage table in `epics.md` does not list Story 1.4. This extends the earlier entry above (#32). Editing them needs the team's approval. → Done 2026-11-24 (#32).
- PR #33 (`story-1-4-travel`) also contains Story 1.3 (#31) and the architecture fixes (#28), which are not merged yet. Merge #28 and #31 first, then update #33 from `main` so its diff shows only Story 1.4 (PR-1/AD-10: one story per PR).
- No test checks that `src/main.tsx` wraps `App` in `ErrorBoundary`. Confirmed again by the verification-gap review of 1.4; see the Story 1.3 entry above (candidate for Story 1.5). → Done 2026-11-24 (#29): `tests/ui/main.test.tsx` imports the real entry point.
- The new public rules API (`apply`, `travel`, `routesFrom`, `daysRemaining`, `TravelOption`/`RouteView`, the new `ReasonCode` members) is described only in spec-1-4's Design Notes. Add a short listing to ARCHITECTURE-SPINE (AD-3/AD-4) before UI Stories 1.6 and 1.7. → Done 2026-11-24 (#35).
- source_spec: `.docs/implementation-artifacts/spec-3-1-goal-call-home-and-end-rules.md`
  summary: Add player copy in `src/ui/copy.ts` for every `ReasonCode`, including `CALL_HOME_NOT_OFFERED` from Story 3.1.
  evidence: The spine's Rules API says every `ReasonCode` needs copy, but `copy.ts` has no reason copy for any code yet (review round 1, BH4); the UI stories that show rejections (1.6, 2.4, 3.2) should add it.
- source_spec: `.docs/implementation-artifacts/spec-gh-50-begin-journey-rejection.md`
  summary: When Story 3.3 adds "New journey" from the summary, test that a rejected `startJourney` with a previous journey in the store keeps the player off the Map. → Done 2026-11-28 (Story 3.3): `tests/ui/JourneySummary.test.tsx` › "FR-1 #50 rejected start after a journey".
  evidence: App's check uses `rejection === null && game !== null`; today every test starts with `game === null`, because the UI has no path back to Start once a journey exists (#50 review, finding 1).
- source_spec: `.docs/implementation-artifacts/spec-stamp-and-stamp-slot.md`
  summary: Before Story 2.5 uses `StampSlot` at 72 px on the Stamps page, settle the numeral style: DESIGN gives one 11 px serif `slot-numeral`, but the mockup's 72 px empty slot uses a 15 px sans numeral at weight 700 with a 2 px dash.
  evidence: `mockups/screens-core.html:249` against DESIGN → Typography `slot-numeral` (Blind Hunter pass 2, finding 2). At 50 px (Story 3.3) the 11 px numeral matches the summary mockup, so only 2.5 is affected.
- source_spec: `.docs/implementation-artifacts/spec-polaroid-and-polaroid-sheet.md`
  summary: Move `MenuSheet` and `RouteSheet` to the shared `src/ui/sheets/sheet.module.css` shell, once PR #73 is merged.
  evidence: The Polaroid sheet spec adds the shared shell but leaves the two other sheets alone, because PR #73 changes them. Without the move, `.layer`, `.scrim` and `.sheet` exist in three copies, and Story 4.3 and 3.2 would have to change each one (elicitation 2026-11-27, Second-Order Thinking). The shell's `.sheet` follows RouteSheet (flex column, gap, 90dvh with scroll), so MenuSheet must override `gap: 0` to keep its rows tight.
- source_spec: `.docs/implementation-artifacts/spec-polaroid-and-polaroid-sheet.md`
  summary: Give MenuSheet and RouteSheet the dark-mode 1 px rule top edge and `tabIndex={-1}` on the dialog, as PolaroidSheet now has. → Done 2026-11-30 (`fix-a11y-sheet-focus`, e2e `sheet-focus.spec.ts`). The move to the shared shell (entry above) is still open.
  evidence: DESIGN.md → Elevation ("Sheets … get a 1 px rule top edge" in dark), and the review finding EC5: without a focusable dialog, a click on sheet text moves focus to the page, and Esc no longer closes the sheet. Both existed before this change and are not fixed here, because PR #73 changes those sheets. The move to `sheet.module.css` above fixes the edge.
- source_spec: `.docs/implementation-artifacts/spec-polaroid-and-polaroid-sheet.md`
  summary: Settle whether DESIGN.md's "album strip of 118 px polaroids" (Journey summary) is the photo height or the whole print, before Story 3.3 uses `Polaroid size="large"`. → Settled 2026-11-27 (Story 3.3, D1): the whole print is 118 px (`size="summary"`).
  evidence: Unverified, medium if wrong. DESIGN → Polaroid gives a "photo area 62–86 px tall", and `large` reads 118 px as the photo height, which makes a print about 171 px wide (two across 375 px). Review finding BH9; settle it with the design files for screen S8/J1 or by a decision of the Story 3.3 owner.
- source_spec: `.docs/implementation-artifacts/spec-gh-78-stamp-angle-content.md`
  summary: The README checklist for adding a destination (FR-19) does not say that the fixed tables in tests/content/content.test.ts (the 8-id list and the stamp-angle table) must be updated too. → Done 2026-11-30 (#102, README step 7).
  evidence: Blind Hunter BH1 in the gh-78 review; "loads home as Bergen and exactly 8 destinations" and the new angle test both list ids, so Madrid/Cape Town (Epic 5) fail them even when every README step is done.
- source_spec: `.docs/implementation-artifacts/spec-3-3-journey-summary-and-new-journey.md`
  summary: Back on the Journey summary should do nothing (EXPERIENCE → IA → Back navigation), but today it leaves the page, as on the Map. Trap Back on both screens with one shared history strategy in the navigation story. → Done 2026-12-07 (#100, `spec-gh-100-back-trap.md`): one "journey guard" history entry in App keeps Back on the Map, the Can't-continue sheet and the summary.
  evidence: Deviation D4 (Christian, 2026-11-27): trapping Back on one screen only would be inconsistent with the Map (Story 1.6 made the same call).
- source_spec: `.docs/implementation-artifacts/spec-3-3-journey-summary-and-new-journey.md`
  summary: The open MenuSheet item (dark-mode 1 px top edge, `tabIndex={-1}` on the dialog, EC5) still gives "PR #73 is changing the sheets" as its reason, but #73 is merged. → Done 2026-11-30: the item itself is fixed (`fix-a11y-sheet-focus`).
  evidence: Story 3.3 review R14 (Blind Hunter); pre-existing item, not caused by 3.3.
- source_spec: `.docs/implementation-artifacts/spec-3-3-journey-summary-and-new-journey.md`
  summary: No automated test pins that the Journey summary renders polaroids with `size="summary"` (D1, 118 px print); only the manual 375 px screenshots would catch a regression.
  evidence: Story 3.3 review R19 (Verification Gap); fix would be a `data-size` attribute on `Polaroid` and one assertion.
- source_spec: `.docs/implementation-artifacts/spec-3-2-call-home-and-cant-continue-sheets.md`
  summary: Test that the Call home sheet reached from the Map names the most recent stamp by its display name and empties the right slot (MapScreen `stampViews`), once Story 2.4 makes stamps reachable in app tests.
  evidence: Story 3.2 review VG4; App-level tests reach the offer only with 0 stamps, and the store has no initial-state seam, so a wrong name or order in `stampViews` passes every test.
- source_spec: `.docs/implementation-artifacts/spec-3-2-call-home-and-cant-continue-sheets.md`
  summary: Test the Call home auto-open on a real return from City day (Story 2.4): it opens once if pending and does not reopen after "Not now".
  evidence: Story 3.2 review BH19; the mount case is covered only by a synthetic `MountLater` harness because City day is not on this branch.
- source_spec: `.docs/implementation-artifacts/spec-gh-92-days-used-after.md`
  summary: `cityDayPlan()` does not say whether the city day would end the journey (the out-of-days end rule that `apply` runs through `withEnd`), as `travelPreview()` does with `outcome`/`failReason`.
  evidence: An ok plan on the last day at a destination ends the journey as `failed`/`outOfDays` (`src/rules/apply.ts` `withEnd`, `src/rules/end.ts`). The City day screen (#91) would show the day box without saying that "End the day" ends the run. Not part of #92, which asked only for `daysUsedAfter`; whether the UI needs it is a Story 2.4 / EXPERIENCE question for Thomas.
- source_spec: `.docs/implementation-artifacts/spec-gh-106-street-drawings.md`
  summary: On short viewports (375 × 667) the arrival sheet starts at y ≈ 111, so only the rooftops of the street drawing show; on wide screens the drawing is a centred 375 px strip.
  evidence: Checked in Chrome at 375 × 667 (GH-106 review, finding 11). The cause is the sheet height and the `.street` layer (`height: min(520px, 70vh)`, `contain`) in `ArrivalSheet.module.css`, Thomas's layout, not the SVGs.

## Deferred from: code review of spec-4-6-playtest-build (2026-12-01)

- No e2e assertion that `record.commit` is a real hash (`/^[0-9a-f]{7,}(-dirty)?$/`) and not "unknown". Low: the commit is shown on Setup and Export before every session (Verification Gap review).
- The CI e2e job's 20-minute limit is not measured since the playtest step (build + Chromium + WebKit) was added. Check the job time on the first CI run of the 4.6 PR. → Done 2026-12-01: 3 min 23 s on #136, WebKit included.
- `playtest-plan.md`, `playtest-report.md` (proposal §4.4, with renewed ticks) and the README line for the four `playtest` scripts wait for #102 to be merged. → Done 2026-12-01 (#136, after #102 was merged).


- source_spec: `.docs/implementation-artifacts/spec-5-3-work-shift-ui-rank-titles-and-transport-icons.md`
  summary: A "how you travelled" row of transport stamp badges on the Journey summary, with the large icons and stamp badges from the transport-icon style test.
  evidence: The game state keeps no trip history, so the row needs a new state field, a change to 5.1's travel rule and 6.1's save check, and Thomas's review; deferred by Christian on 2026-12-08 (5.3 spec D2) as a buffer item for the Thursday stop.
- source_spec: `.docs/implementation-artifacts/spec-6-1-autosave-and-continue-journey.md`
  summary: Test that the unreadable-save banner is gone when the player returns to Start after starting a journey in the same page load.
  evidence: Verification-gap review of Story 6.1 found no test for `setNotice(null)` in `beginJourney` (App.tsx); low value next to the Thursday cut.
- source_spec: `.docs/implementation-artifacts/spec-gh-160-map-land-and-europe-inset.md`
  summary: The clip boxes in tools/map/build-land.mjs are copied by hand from WorldMap (VIEW, EUROPE_BOX); add a test that the generated land covers them, or export the boxes from the generator.
  evidence: Review gh-160 (E9, V3, B6). Changing EUROPE_BOX or INSET_FRAME without regenerating land.ts would leave straight coast cuts in the inset with every test green.
- source_spec: `.docs/implementation-artifacts/spec-gh-160-map-land-and-europe-inset.md`
  summary: Map text is about 9.5 px on a 320 px screen, under NFR-5's 11 px; pre-existing before gh-160.
  evidence: Review gh-160 (B9). The map scales with the column width; tests check 11 px only at the 375 px reference. Documented as a weak point in DESIGN → Region loupe.
