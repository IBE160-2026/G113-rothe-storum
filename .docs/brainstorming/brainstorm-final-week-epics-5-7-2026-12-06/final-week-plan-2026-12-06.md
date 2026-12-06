# Final-week plan: from finished core to an online edition (6–15 Dec 2026)

**Date:** 2026-12-06 · **Proposed by:** Christian Storum, with Claude Code (brainstorming session, Creative Partner mode) · **To agree:** Thomas Rothe, by approving this PR (review stop 1) · **Status:** proposed

**Source:** the session log [`.memlog.md`](.memlog.md) (99 entries; every idea is marked with who it came from). The overview diagram is [`final-week-plan.svg`](final-week-plan.svg).

## The goal

**However far we get, an edition of Worldbound is online on 15 December.** Every review stop ends in an edition that can be published:

| Edition | When | Contents |
|---|---|---|
| `v1.0-core` | Thu 10 | The finished core (Epics 1–4) + autosave (6.1), online through GitHub Pages |
| Work, batch 1 | Fri 11 | + Work in Copenhagen, Paris, London and Rome, rank titles, new transport icons |
| Work, batch 2 | Sat 12 | + Istanbul, New York, Tokyo and Sydney, city maps, hostel cards (sounds if time) |

If a later batch is not green by its gate, the previous edition is what we submit. Nothing is lost.

## Decisions for Thomas to agree

What the assessment guide requires, and what is a recommendation: the guide does not require any extension feature. It does require that what is left out or changed is described and justified (criterion 2), and it rewards traceable decisions (criterion 1, 30 %). The choices below are the team's. The coach's suggestions are marked as such in the session log.

1. **Option B, released on two tracks.** The core plus autosave (6.1) is tagged `v1.0-core` on Thursday 10. The extended version is built on its own branches and merged only if it is green and reviewed by Saturday 12.
2. **The app goes online.** A GitHub Actions workflow publishes `main` to GitHub Pages: a static build with no server and no keys (NFR-3, NFR-9). The playtest build is never published. The README's local instructions remain the official way to run the game. To check on Monday: whether Pages is allowed in the IBE160-2026 organisation.
3. **Work (Epic 5) comes back as the extension, ahead of Nomad.** A shift is 5 questions at €24 per correct answer and costs 1 day. Work is offered only in cities whose question set has been checked (Decision O). **Decision P is kept**: a shift available here and now prevents "stranded" and "out of days".
4. **30 days are kept** (a deviation from Decision J, PRD §9.3). The balance test passes with 21 days, so §9.3 would adopt 21. We keep 30 because Work gives the spare days a price, which is the extension's own answer to SM-2b. That 21 days would mean rewriting the tests in 29 files was a factor too. SM-2b stays failed in the playtest report, and Work's effect on it is a **hypothesis that has not been measured**. SM-C1 (no extension work while the playtest fails) is met by building Work as the PRD's planned remedy for this very measure, behind the `v1.0-core` safety net.
5. **More than 5 stamps is rewarded.** The Journey summary shows a rank title: **Explorer** (5 stamps), **Globetrotter** (6–7) or **True Nomad** (8). It is shown on the summary only. No new rule is needed: the goal is already "at least 5", and SM-3 guarantees that 6 or more stamps need Work.
6. **Content per city, first round:** 15 questions and 5 pictures (local food, local animals, local sights) in one consistent illustrated style, plus an illustrated city-map header with the two sights as pins and a hostel card at today's price. Cities are shipped one at a time, in this order: Copenhagen, Paris, London, Rome, then Istanbul, New York, Tokyo, Sydney.
7. **Fact checks:** two independent subagents check each question, and Christian checks every row of a review table per city (question, answer, source link, both verdicts). This keeps all three NFR-8 steps. What the agents catch and what Christian corrects is logged as evidence of how the AI was supervised.
8. **Roles for Epic 5:** Thomas leads 5.1 (the Work rules and Decision P, with tests named by FR) and Christian reviews. Christian leads 5.2 (content) and 5.3 (the quiz screen) and Thomas reviews.
9. **The review rule** (see below).

## The review rule

Learned from the end-to-end test work, where every small change went back and forth:

- **Four review stops, not a stream of small PRs.** Each stop has a fixed day (see the plan).
- **Approve-with-changes is binding.** When the reviewer asks for changes and the author makes them as asked, the work is merged without another review round. The only exception is a point the reviewer marks **"re-check"**.
- **Same-day review.** A stop is reviewed on the day it opens. If the reviewer cannot make it, they say so in the morning, so the plan can be cut instead of slipping.

## What we ask of Thomas

- Be available at the four stops (Mon 7, Thu 10, Fri 11, Sat 12), and review on the same day.
- Own Story 5.1 from spec (Mon) to PR (Wed).
- Close Story 4.3, including the VoiceOver pass by a person.
- Agree to this plan and the review rule by Monday evening. **If the stops cannot be committed to, say so on Monday**, so that we can cut more on Monday rather than discover it on Saturday.

## Scope (MoSCoW)

| | Contents |
|---|---|
| **Must** | Close Epic 4 · autosave (6.1) · the `v1.0-core` tag · **the app online** · this decision record · the review rule · README · retrospective for Epics 1–4 · reflection report |
| **Should** | Work 5.1–5.3 with Decision P in the 4 European cities · rank titles · transport icons |
| **Could** | Istanbul, New York, Tokyo and Sydney · city-map headers · hostel cards · stamp and transport sounds · postcard |
| **Won't this time** | City music · Nomad mode (6.2) · accommodation tiers (FR-17) · night departures (FR-23) · Madrid and Cape Town (FR-19) · 10 pictures per city · 21 days |

The "Won't" items are recorded as deliberate cuts, with these reasons. They are not forgotten work.

## Day by day

| Day | Christian | Thomas | Stop or gate |
|---|---|---|---|
| **Sun 6** | Send this plan | Review #139 and #138, answer #137, read this plan | |
| **Mon 7** | Course-correction proposal (PRD §9.2/§9.3, epics) based on this record. 6.1 spec. Style test with the 3 transport icons. Questions for Copenhagen and Paris. Check that Pages is allowed | 5.1 spec, agree the Work types with Christian. VoiceOver pass (4.3) | **Stop 1:** this plan approved |
| **Tue 8** | Autosave rules and storage, with tests. Questions and review tables for London and Rome | 5.1 Work rules and tests. Find a person outside the team for 4.5 | |
| **Wed 9** | Autosave UI (Continue journey, corrupt save), e2e tests, Pages workflow. Open the `v1.0-core` PR | Finish 5.1 and open its PR. Close 4.3 | |
| **Thu 10** | Review 5.1. Quiz screen (5.3) on a branch. Questions for Istanbul and New York | Review `v1.0-core` | **Stop 2:** both merged, `v1.0-core` tagged, **online**. Stop rule: autosave not merged by Thursday evening → cut |
| **Fri 11** | PR "Work batch 1": quiz screen, 4 European cities, icons, rank titles. Questions for Tokyo and Sydney | Review batch 1. Retrospective (both) | **Stop 3:** batch 1 merged and online |
| **Sat 12** | PR "Work batch 2": the other 4 cities, city maps, hostel cards. Then sounds | Review batch 2. Balance test with Work | **Stop 4. Gate:** not merged by Saturday evening = not submitted |
| **Sun 13** | Reflection report, README, docs | Reflection report, checks | **Feature freeze** |
| **Mon 14** | 4.5: README test by an outside person, repo check, final logs | Same | |
| **Tue 15** | Tag the release, submit, the edition online | | **Deadline** |

## Risks

| Risk | Countermeasure |
|---|---|
| Too much content for one week | 5 pictures per city in the first round; city by city; batch 2 is "Could" |
| Review becomes the bottleneck | Four stops, one PR per batch, contact sheets of the pictures and review tables instead of file-by-file review, approve-with-changes |
| Work touches the end rules days before the freeze | Decision P is specified with its four tests; `v1.0-core` is the fallback |
| Pages not allowed in the course organisation | Checked Monday; if not allowed, the README's local run is the delivery, and we ask the course staff |
| Work's effect on SM-2b is unmeasured | Recorded as a hypothesis, not a result |

## Next steps after approval

1. Christian: course-correction proposal (`bmad-correct-course`) to bring the PRD (§9.2, §9.3, FR-15) and `epics.md` in line with this record.
2. Both: specs for 6.1 and 5.1 on Monday (`bmad-build`).
3. `sprint-status.yaml` on `main`: Epic 5 stories added when their specs exist (rule #104).

## AI involvement

The ideas were generated in a brainstorming session (`bmad-brainstorming`, Creative Partner mode). Christian generated most of the ideas and made every decision; Claude contributed suggestions, marked `by coach` in the log. Claude pushed back on two ideas, and Christian changed course on both: work costing no days (it breaks SM-3 and SM-C2) and Christian only spot-checking the facts (it weakens NFR-8). Claude also pointed out that keeping 30 days deviates from Decision J. The MoSCoW sorting and the day plan are Claude's proposal, approved by Christian before this PR.
