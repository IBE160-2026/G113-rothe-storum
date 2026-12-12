# Sprint Plan — WORLDBOUND: NOMAD (2026-11-13 → 2026-12-15)

**Status:** proposed by the AI agent (Claude Code) on 2026-11-13; adjusted on 2026-11-16 after Thomas Rothe's review of the planning pull request (PR #4): UI starts in S1, both team members test and review the rules logic, and Story 1.2 has an owner. Team split adjusted on 2026-11-27 (#11): Christian takes over UI stories 2.5, 3.2 and 3.3. Final week replanned on 2026-12-07 (#142) from the final-week plan approved with changes by Thomas Rothe (#140); see "Final week (S4 and Final)" below.
**Source:** `.docs/planning-artifacts/epics.md` · story status: `sprint-status.yaml` (BMAD tracking file).
**Deadline:** Tuesday 2026-12-15 (submission). 32 days, about 4.5 weeks.

## Principles

1. **CORE first.** Epics 1–4 must be finished, tested and playtested before any EXT work starts (PRD §9.2, SM-C1). *Applied 2026-12-07:* SM-2 passed and SM-2b failed. EXT work starts only behind the `v1.0-core` tag, and closing Epic 4 stays priority 1 (PRD SM-C1, Decision S).
2. **Small and steady.** One story = one branch = one pull request, reviewed by the other team member (PRD §6). Aim for several merged PRs per week, so the history shows steady progress (assessment criterion 1).
3. **Tests in the same PR.** A rules story is not done without its FR-named tests (AD-10). A UI story is not done before the reviewer has run it.
4. **Log every session.** Use `sesjonslogg` in every Claude Code session. The PR links the log and names the story and FR ids. When AI output is rejected or corrected, write it down.
5. **Freeze before the deadline.** No new features after Sunday 2026-12-13. The last two days are for checks only.

## Timeline

| Sprint | Dates | Goal | Stories | Exit criterion |
| --- | --- | --- | --- | --- |
| **S0 — Plan and scaffold** | Fri 13 – Wed 19 Nov (extended from Sun 15 Nov) | Planning merged; project runs | Review and merge the planning PR · 1.1 · 1.2 | `npm run dev` and `npm test` work from the README |
| **S1 — Rules core** | Mon 16 – Sun 22 Nov | All core rules done and tested, no UI dependency | 1.3 · 1.4 · 2.1 · 3.1 · 2.2 (AI drafts, review starts) · UI: 1.5 · 1.6 (static, built against the types from 1.3) | Rules tests green for FR-1, 4, 6–14, 21, 22; UJ-1 and UJ-2 pass as rules tests; start screen and a static map screen run in the browser |
| **S2 — Playable UI** | Mon 23 – Sun 29 Nov | Full journey playable in the browser | 1.6 finished (wired to the rules) · 1.7 · 2.3 · 2.4 · 2.5 · 3.2 · 3.3 · 2.2 finished | A full journey can be played on a phone from start to summary |
| **S3 — Verify and playtest** | Mon 30 Nov – Sun 6 Dec | CORE proven and accessible | 4.1 · 4.2 · 4.3 · 4.4 (playtest Thu 3 – Sat 5 Dec) · bug fixes | All tests green; playtest report written; Epic 1–4 retrospective |
| **S4 — Final week** (replanned 2026-12-07, #142) | Mon 7 – Sun 13 Dec | Priority 1: close Epic 4 · Priority 2: `v1.0-core` online · Priority 3: Work batch 1 (conditional) | 4.3 · 4.4 · 4.5 prepared · 6.1 · Pages workflow · 5.1 · 5.2 · 5.3 | `v1.0-core` tagged and online by Thu 10; batch 1 merged by Sat 12 or left out; feature freeze Sun 13 |
| **Final** | Mon 14 – Tue 15 Dec | Delivery | 4.5 (README test by a person outside the team) · repo check · final logs · tag release | Submitted Tue 15 Dec, with an edition online |

S0 extended (2026-11-17): the planning PR was merged on 16 Nov, but 1.1 (PR #19) and 1.2 were not merged by Sun 15 Nov. S0 now ends Wed 19 Nov and overlaps the first half of S1. S1 keeps its dates: rules work that needs the scaffold (1.3 onwards) starts once 1.1 is merged, and S1's exit criterion is unchanged. If S1 slips as a result, the same rule applies as below: S4 is dropped, not S3.

Buffer: UI starts in S1 so S2 is not overloaded; the UI track builds the UI shell, design tokens and the first screens against the types from 1.3 while the rules are implemented. If S2 slips, S4 is dropped, not S3.

## Why this order

- Rules first (S1) because they are pure, quick to test, and everything else depends on them (AD-1, AD-2). It also gives the team the strongest QA evidence early (assessment criterion 3).
- UI starts in S1 with 1.5 and a static 1.6 (Thomas Rothe's suggestion in the review of PR #4). The UI track then has its own stories in S1, and S2 no longer holds eight UI stories. The rules stay independent of the UI (AD-1–AD-3), so the two tracks can run in parallel.
- Content (2.2) starts in S1, because the three-step pipeline (AI draft → AI fact-check → Christian's final check of facts and photo licences) is the slowest step that cannot be compressed.
- The playtest sits early in S3, so there is still a week to act on the results and on SM-2b.

## Final week (S4 and Final)

Source: the final-week plan, `.docs/brainstorming/brainstorm-final-week-epics-5-7-2026-12-06/final-week-plan-2026-12-06.md` (#140), and PRD §9.11 (Decisions R–U).

**Review rule** (learned from Story 4.2, where every small change went back and forth):
- **Four review stops**, not a stream of small PRs: Mon 7 (#142 and the #143 re-check), Thu 10 (`v1.0-core`), Fri 11 (Work batch 1), Sat 12 (last merge).
- **Approve-with-changes is binding.** When the reviewer asks for changes and the author makes them as asked, the work is merged without another round. The only exception is a point the reviewer marks **"re-check"**.
- **Same-day review.** A stop is reviewed on the day it opens. A reviewer who cannot make it says so in the morning, so the plan is cut rather than slipped.

**Stop rules:** 6.1 not merged by Thu 10 in the evening → cut, and `v1.0-core` is the core alone. Not merged by Sat 12 in the evening → not submitted.

**Change to Stop 4 (Christian Storum, 2026-12-12, evening):** the last merge moves from Saturday evening to Sunday 13 December, before the 17:00 freeze. Thomas reviews and merges #187 (README run and Quick start), #192 (a one-line accessibility fix in `DayCompleteScreen.tsx` with a test) and #193 (keyboard check) on Sunday. The reason: these PRs were opened on Saturday evening after the manual tests, and the plan has room for one more day. Nothing else moves: the freeze stays at 17:00 on Sunday, and no new features are merged. Thomas has not confirmed the change yet; he does so in his review on Sunday. The README run (4.5) was done on Saturday 12 December, not Monday 14.

**Buffer** (PRD §9.2): only with a new confirmation from Thomas, asked at Stop 2 (Thu 10). Buffer work may start once confirmed, but is merged only after batch 1 and only by Stop 4 (Sat 12): (a) Work batch 2, (b) sound effects, (c) the postcard. **Cut rule (Thomas Rothe, 2026-12-07, review of #147):** the buffer is optional and not promised. It is cut automatically if the core, autosave (6.1), Work batch 1 or the required documentation is not finished. This also applies to the sounds and the postcard.

| Day | Christian | Thomas | Stop |
|---|---|---|---|
| Mon 7 | #142 (this change) · 6.1 spec · style test with the transport icons · questions for Copenhagen and Paris | 5.1 spec · VoiceOver pass (4.3) | Stop 1: #142 and the #143 re-check |
| Tue 8 | Autosave rules and storage with tests · questions for Tokyo (first) and London | 5.1 rules and tests · find a person outside the team for 4.5 | |
| Wed 9 | Autosave UI and e2e · Pages workflow · open the `v1.0-core` PR | Finish 5.1 · close 4.3 | |
| Thu 10 | Review 5.1 · quiz screen (5.3) on a branch · buffer, if confirmed | Review `v1.0-core` · answer the buffer question | Stop 2: `v1.0-core` tagged and online |
| Fri 11 | PR "Work batch 1" | Review batch 1 | Stop 3 |
| Sat 12 | Retrospective (Epics 1–4, `bmad-retrospective`) · reflection report | Retrospective · balance test with Work (incl. whether 8 stamps can be reached) | Stop 4: last merge |
| Sun 13 | Reflection report · README · docs | Reflection report · checks | Feature freeze |
| Mon 14 | 4.5 README test · repo check · final logs | Same | |
| Tue 15 | Tag the release · submit | | Deadline |

## Team split (agreed in review of PR #4)

Agreed in Thomas Rothe's review of PR #4 (2026-11-15; approved 2026-11-16); closes PRD Open Question 3.

| Area | Lead | Reviewer |
| --- | --- | --- |
| 1.1 scaffold, 1.2 content data and validation, rules (1.3, 1.4, 2.1, 3.1), tests 4.1 | Christian | Thomas |
| UI (1.5–1.7, 2.3, 2.4), e2e 4.2, a11y 4.3 | Thomas | Christian |
| UI: Polaroid components (`Polaroid`, `PolaroidSheet`), 2.5, 3.2, 3.3 | Christian | Thomas |
| Content 2.2 (AI drafts, fact-check) | Christian | Thomas |
| Playtest 4.4, README 4.5 | both | both |
| 5.1 Work rules (decided 2026-12-06, #140) | Thomas | Christian |
| 5.2 trivia content, 5.3 quiz screen, 6.1 autosave, Pages (decided 2026-12-06, #140) | Christian | Thomas |

**Adjusted 2026-11-27 ([#11](https://github.com/IBE160-2026/G113-rothe-storum/issues/11)):** Christian takes over UI stories 2.5, 3.2 and 3.3 and builds the Polaroid components as a small, separate PR before 2.4 and 2.5. This makes both members visible as story leads in the history and spreads the six remaining S2 UI stories over two people. Order for Christian: 3.3 (after #73 is merged), 2.5, then 3.2 (after 2.3 and 2.4, so the two of us do not edit the same files at the same time). Agreed orally between Thomas and Christian; recorded in #11.

Both team members write and review tests for the rules logic (1.3, 1.4, 2.1, 3.1, 4.1), so the quality assurance of the rules does not rest on one person.

## Risks and countermeasures

| Risk | Countermeasure |
| --- | --- |
| UI takes longer than planned (UX spec is detailed) | Build to the core screens first; visual polish (illustrations, loupe details) can follow placeholders. Story ACs are the minimum. |
| Content review becomes a bottleneck | Start in S1; placeholders allowed (Decision B). |
| Commits cluster at the end | One PR per story; S0–S2 already give about 15 PRs. |
| Only one person visible in the history | Both lead stories and both review PRs. |
| EXT tempts before CORE is stable | SM-C1: no EXT while core tests or the playtest fail. |
| Work's effect on SM-2b is unmeasured | Recorded as a hypothesis (PRD Decision R), not a result. |
| 8 stamps (Worldbound) may not be reachable with work in only four cities | Checked in the balance test with Work (Sat 12); if it is not reachable, the title is kept and the finding is recorded. **Outcome (12.12, #148):** 8 is not reachable at €24 (the cheapest 8-stamp journey is €45 short), 7 is. Deviation, approved by Thomas: Worldbound moves to 7–8 stamps; the finding is kept in `tests/balance/balance.test.ts`. |
