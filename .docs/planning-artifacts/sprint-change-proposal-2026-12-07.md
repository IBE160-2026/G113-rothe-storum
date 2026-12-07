# Sprint Change Proposal: the final week (#142)

- **Date:** 2026-12-07
- **Trigger:** the final-week plan (`.docs/brainstorming/brainstorm-final-week-epics-5-7-2026-12-06/final-week-plan-2026-12-06.md`), approved with binding changes by Thomas Rothe on 2026-12-06 (review of #140, his comment on #142). The planning artifacts still described the plan from before the playtest.
- **Workflow:** `bmad-correct-course`, incremental mode: ten edit proposals, each approved one by one by CSE (Christian Storum) on 2026-12-07.
- **Status:** approved by CSE 2026-12-07. **Approved with changes by Thomas Rothe on 2026-12-07 (review of #147, stop 1).** He confirmed the two points that were new since #140: Tokyo instead of Rome in batch 1, and the earlier start of buffer work (section 3). His binding change, the cut rule for the buffer, is added to PRD §9.2 and Decision S, `epics.md` and `sprint-plan.md`.

## History

1. **The plan (#140)** was proposed by Christian in a brainstorming session with Claude Code on 2026-12-06. Thomas approved it with six binding changes: close Epic 4 first; autosave and a playable core online second; Work third and conditional; batch 2 out of scope; 30 days kept as a documented deviation and a test finding, not a resolved one; Epics 6–7 do not start except 6.1.
2. **Pages (#141):** checked with `gh api` on 2026-12-07. The course staff have enabled GitHub Pages (`build_type: workflow`), so the online edition is no longer conditional.
3. **During this workflow (2026-12-07), CSE changed four things against the plan or Claude's first draft:**
   - **Batch 2 as a buffer:** CSE asked whether the other four cities could be added if there is time. Batch 2 is "Won't" under Thomas's decision 4, so it became buffer item (a), which needs a new confirmation from Thomas, like the sounds and the postcard.
   - **Tokyo instead of Rome:** CSE wants work in Tokyo. Claude checked the route data: Tokyo is left only by plane, and its cheapest way out is €300. Claude laid out three options (swap Rome for Tokyo, Tokyo as a fifth city, Tokyo first in the buffer) and recommended the swap. CSE chose the swap, with "Tokyo first in the buffer" as the fallback.
   - **Rank-title names:** the plan's Explorer / Globetrotter / True Nomad clash with Explorer mode and the "Explorer passport" cover. CSE first suggested names like Tourist, Backpacker or Anthropologist. Claude advised against "Backpacker" (PRD §1.1: the game never uses another game's name) and "Traveller" (the default traveller name). CSE chose **Tourist / Globetrotter / Worldbound**, and that only journeys that reach the goal get a title.
   - **Day plan:** Claude suggested spreading the trivia over four days to protect the fact check. CSE has capacity and kept the plan's pace (Copenhagen and Paris Monday, Tokyo first and London Tuesday). Claude then suggested that buffer work may *start* once Thomas confirms it on Thursday but is *merged* only after batch 1. CSE accepted.
4. **Claude's findings during the analysis**, all accepted:
   - #142's body says "8 cities"; Thomas's decision 4 limits batch 1 to four. Thomas's decision is followed.
   - The 8-stamp title may not be reachable with work in only four cities. It is added to the balance test with Work (Sat 12).
   - Browser storage on Pages is shared by every site under `ibe160-2026.github.io`. Checked in `src/app/storage.ts`: every key already uses the `worldbound.` prefix, and the playtest "Delete" removes only those (line 134). This is now an architecture rule for 6.1.

## 1. Issue summary

The core (Epics 1–4) is built and tested, and the playtest on 2026-12-02 passed SM-2 (5 of 5) and failed SM-2b (1 of 5). Under §9.3 the balance test was run with 21 days and passed 4 of 4, so Decision J says to adopt 21 days. The team decided instead to keep 30 days, publish a safe edition online, and build Work as a conditional extension in the last week. The PRD, the epics and the sprint plan did not describe any of this: §9.2 still put Work before saving and listed Nomad mode as planned, §9.3 still pointed to 21 days, and the sprint plan's S4 said "one EXT item".

**Evidence:** `playtest-report.md` (SM-2b 1 of 5; far travellers used 16, 16 and 17 of 30 days; 21-day balance test 4/4 on `dd880d3`), the final-week plan and Thomas's decisions on #140 and #142, `content/routes.json` (Tokyo routes: plane only, €300–600).

## 2. Impact analysis

- **Epic 4:** not changed. It stays priority 1 (4.3, 4.4, 4.5). Story 4.4's AC ("the lever is applied … and the decision is logged") is met by Decision R and Thomas's update of `playtest-report.md` in #143.
- **Epic 5:** goes from outline to the final week's batch 1 with owners. 5.2 is reduced from 8 cities to 4 (Copenhagen, Paris, Tokyo, London). 5.3 gains rank titles (FR-25) and transport icons.
- **Epic 6:** 6.1 moves ahead of Work into `v1.0-core`; 6.2 Nomad mode is "Won't this time".
- **Epic 7:** "Won't this time"; sound effects (FR-24) only as a buffer item.
- **PRD:** §9.2, §9.3, SM-C1, NFR-2, NFR-8, the glossary and UJ-3 are updated; §4.16 (FR-25) and §9.11 (Decisions R–U) are added. The core rules, FR-1 – FR-24, the addendum values and SM-1 – SM-3 are unchanged.
- **Architecture:** Deferred → Hosting now describes the Pages workflow and the storage rule. AD-1 – AD-10 are unchanged.
- **UX:** EXPERIENCE.md is not changed here. The rank-title strings and the Work screens belong to Story 5.3.
- **Technical:** none in this PR. The Pages workflow (6.1/v1.0-core) and FR-25's query (5.3) come in their stories.
- **`sprint-status.yaml`:** not touched (rule #104). Epic 5 stories are added on `main` when their specs exist.

## 3. Recommended approach

**Direct adjustment** within the existing epic structure, with an MVP review of the extension (deliberate cuts). Rollback is not relevant: no completed work is undone.

- **Effort:** low for the documents (this PR). The work it plans is the final week itself.
- **Risk:** medium, and contained. Every stop ends in an edition that can be published, and `v1.0-core` (safe point `v0.9-pre-extension`) is the fallback if Work is not green by Saturday.
- **Confirmed by Thomas in this PR's review (2026-12-07):**
  1. **Tokyo instead of Rome in batch 1** (Decision S). Same size; Thomas had approved "the four European cities" in #140.
  2. **The earlier buffer start** (Decision S, §9.2): buffer work may start once confirmed on Thursday, but is merged only after batch 1 and only by Saturday.
  3. **His binding change:** **Cut rule (Thomas Rothe, 2026-12-07, review of #147):** the buffer is optional and not promised. It is cut automatically if the core, autosave (6.1), Work batch 1 or the required documentation is not finished. This also applies to the sounds and the postcard.

## 4. Detailed change proposals (all approved by CSE)

| # | Artifact | Change |
|---|---|---|
| 1 | PRD §9.3, §9.11 | Outcome sentence; **Decision R**: 30 days kept as a documented deviation from Decision J; SM-2b stays failed; Work's effect is an unmeasured hypothesis |
| 2 | PRD §9.2, §9.11 | New order (6.1 → Work batch 1 in Copenhagen, Paris, Tokyo, London), buffer (a) batch 2, (b) sounds, (c) postcard, "Won't this time" list; **Decision S** with Tokyo instead of Rome and the buffer change |
| 3 | PRD SM-C1, §9.2 intro | A note on how SM-C1 was applied, without changing the metric |
| 4 | PRD NFR-8, §9.11 | Two independent fact-check agents and a review table per city for trivia; **Decision T** |
| 5 | PRD §4.16, glossary, NFR-2, FR index, §9.11 | **FR-25** rank titles Tourist (5), Globetrotter (6–7), Worldbound (8), only when the goal is reached; **Decision U** |
| 6 | PRD UJ-3 | Delivered-scope note: playable with Tokyo in batch 1 |
| 7 | `epics.md` | Requirements inventory, FR coverage map, epic list, Epics 5–7 |
| 8 | `sprint-plan.md` | Status line, principle 1, S4 and Final rows, "Final week" section (review rule, stop rules, buffer, day plan), team split, two risks |
| 9 | `ARCHITECTURE-SPINE.md` | Deferred → Hosting: Pages workflow, sub-path `base`, the shared-origin storage rule |
| 10 | PRD frontmatter, §13 | `updated: 2026-12-07`; revision log entry |

The exact before and after text is the diff of this PR.

## 5. Implementation handoff

**Scope: moderate.** The backlog is reorganised. No replan of the core or the architecture is needed.

| Who | What |
|---|---|
| Thomas | Review this PR (stop 1; done 2026-12-07, approved with changes). Re-check of #143 point 1. Story 5.1 (#143, #146). |
| Christian | Story 6.1 spec (`bmad-build`) with the storage rule from section 9; the transport-icon style test; trivia for Copenhagen and Paris (5.2); the Pages workflow by Wednesday. |
| Both, on `main` after merge | `sprint-status.yaml`: Epic 5 and 6.1 stories added when their specs exist (#104). |

**Success criteria:** this PR is reviewed by Thomas; `v1.0-core` is tagged and online on Thursday 10 December; batch 1 is merged by Saturday 12 December or left out as planned.

## AI involvement

Claude Code (Opus 5.5) ran the `bmad-correct-course` workflow, read the planning artifacts, checked the route data, the storage code and Pages, drafted all ten proposals and wrote them into the files. CSE approved each proposal one by one, chose the options in section History and changed four of them. The decisions are Christian's and Thomas's; Thomas has not yet confirmed the two new points.
