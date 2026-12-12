---
title: 'Story 5.2 — Trivia content, batch 1'
type: 'feature'
created: '2026-12-08'
status: 'done'
baseline_commit: '3de4b82d69ca48bb482702dddc393a669b9e5f77'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/.docs/implementation-artifacts/epic-5-context.md'
  - '{project-root}/.docs/implementation-artifacts/spec-5-1-shift-and-question-sequence-rules.md'
  - '{project-root}/.docs/content-review/story-5-2-copenhagen-questions.md'
  - '{project-root}/.docs/content-review/style-test-transport-icons/README.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Work exists only where a full, reviewed question sequence is merged (Decision O). Today no city has one, so 5.1's rules and 5.3's quiz have nothing to run on, and UJ-3 (Amira in Tokyo) cannot be played.

**Approach:** One content kit per city, for Copenhagen, Paris, Tokyo and London in that order (Decision S). Each kit has `content/questions/<destId>.json` (15 questions in 5.1's `Question` shape), 3 new pictures (local food, a local animal and one more local motif) in the polaroid line style, while its 2 sight questions show the city's existing sight polaroids (D3), and a review table that follows NFR-8 and Decision T. Each city ships as its own reviewable unit. Copenhagen and Paris share one PR on `story-5-2-copenhagen-paris` (approved by Christian 2026-12-07). Lead Christian, reviewer Thomas.

**Decisions:**
- One spec covers all four cities as one repeated kit (Christian, 2026-12-08, step 1 of bmad-build).
- Copenhagen and Paris questions were drafted and checked on 2026-12-07 (`e26ee23`, `dea0e76`). This spec takes that work as is and does not redo it.
- **D1 — Pictures are a schema field** (Christian, 2026-12-08). Each question file gets `pictures: [{ id, image, imageAlt, source, author, licence }]` with exactly 3 entries, the new drawings (`image` = `assets/quiz/<destId>-<id>.svg`, `imageAlt` ≤ 120 characters, as for the sights). A question gets an optional `picture` naming one of them. A sight question has no `picture`: `nextQuestion` shows its sight's own polaroid (`image` and `imageAlt` from `content/sights.json`), so the credit lives in one place (D3). The schema rejects a `picture` that does not exist, a picture that no question uses, and a `picture` on a sight question. Any other question without `picture` shows none. *(2026-12-10: 3 entries instead of 5, as a consequence of D3; Thomas informed on #161.)* This changes 5.1's schema, so Thomas must agree, on #146 or in this PR.
- **D2 — The content merges only together with, or after, 5.3's shift screen** (Christian, 2026-12-08). Content PRs can be reviewed and approved before that. Reason: under Decision P, an available shift keeps the journey from ending. A question file on `main` without a quiz screen leaves a broke player neither stranded nor able to work. 5.2 cannot be `done` before 5.3.
- **D3 — 3 new drawings per city, 12 in all; the sight questions reuse the polaroids** (revised 2026-12-10). The two sight questions show the city's own sight polaroids from `public/assets/sights/`, so the quiz links to what the player has seen in the album. Each city gets 3 new drawings: local food, a local animal and one more local motif that is not one of its sights. *Originally (Christian, 2026-12-08): 5 new drawings per city, 20 in all, and the sight pictures were new drawings. Revised by Christian on 2026-12-10 to save drawing time; approved by Thomas on #140 (point 3).* Whether the sight question keeps the line "You saw this in your album" is 5.3's copy.
- **D4 — One spec, kept whole above 1,600 tokens** (Christian, 2026-12-08).

## Boundaries & Constraints

**Always:**
- 5.1's schema is the contract (#146): 15 questions, ids `<destId>-q01…q15`, 4 distinct options, one `correct`, `source` a URL, `topic` a kebab id, exactly 2 questions with different `sightId`s from that city. The answer to each sight question must appear in that sight's `fact` in `content/sights.json` (FR-16). The fact check confirms this, not the schema.
- NFR-8 and Decision T per city: Claude drafts. Two independent subagents check every question without seeing each other's verdicts: A against the listed source, B against other sources. Every change is re-checked by both. The review table (one row per question: question, answer, source, A, B, change, Christian ☐) is committed with the content. Christian ticks every row before merge, and Thomas reviews the PR. What the agents flagged and what Christian changed stays in the table as evidence.
- Tokyo gets an extra stereotype check (Decision S). Every city keeps at least one question about a living local animal (Decision T, the animal picture).
- A distractor must not hint at another question's answer. A wrong option must not be guessable from era or style.
- Pictures follow the photo rule (NFR-8): AI-drawn after a freely licensed reference photo, with source, author and licence recorded. There are no people and no stereotypes. Nothing under copyright is the main motif: no Little Mermaid, no Eiffel Tower at night, no picture centred on the Louvre pyramid. These limits are recorded in each review table.

**Never:** no change to how the rules behave (D1 only adds the picture to `nextQuestion`), and none to the quiz screen, the copy or rank titles (5.1, 5.3). No change to `config.work` or `totalDays`. No batch 2 cities in this spec: they are a separate buffer item (Thomas, #140, 2026-12-10), merged only after this batch. No picture of Edvard Eriksen's statue in any form.

</frozen-after-approval>

## Code Map

- `content/questions/copenhagen.json`, `paris.json` — done; the pattern for Tokyo and London.
- `.docs/content-review/story-5-2-copenhagen-questions.md` — template for each review table (process, schema check, table, rounds, other findings).
- `content/sights.json` — the sight facts the 2 sight questions must match. Tokyo: Senso-ji (628, Kaminarimon), Skytree (634 m, 2012). London: Tower of London (1066, Crown Jewels), British Museum (1753/1759, Rosetta Stone).
- `src/content/schema.ts`, `src/content/load.ts`, `src/rules/types.ts` on `origin/story-5-1-work-rules` (#146) — `questionSchema` (strict object, ~l. 210–265) and the `sightId` check (~l. 440–458). Add `pictures` and `picture?` (D1) next to them, in the same style. `QuestionView` in `queries.ts` passes the picture on to 5.3 (`image`, `imageAlt`) and never passes `correct`.
- `tests/content/questions.test.ts:52` and `tests/rules/work.test.ts:81` (#146) — both expect an empty folder. The first 5.2 PR after #146 rewrites them to "only cities with a reviewed file have work".
- `tools/sight-drawings/lib.py`, `README.md` — the polaroid drawing pipeline (reference photo → SVG, hatching, line weights). Reuse it for the pictures. #106 showed that simpler drawings are rejected.
- `public/assets/streets/README.md` — the per-drawing credit table to copy.
- `.docs/content-review/style-test-transport-icons/README.md` — the chosen line style (fine line, `currentColor`).
- `README.md` → "Editing game content", "Content and image credits" — add questions and quiz pictures.

## Tasks & Acceptance

**Execution:**
- [x] `content/questions/tokyo.json`, then `london.json` — 15 questions each, 2 with `sightId`. Run the two-agent check and Christian's changes as for Copenhagen — FR-16, Decision T
- [x] `.docs/content-review/story-5-2-{tokyo,london}-questions.md` — review table and rounds. For Tokyo, also a stereotype section — NFR-8
- [x] `tools/sight-drawings/` (reuse `lib.py`) and `public/assets/quiz/` — 3 new drawings per city (D3; the 2 sight pictures reuse `public/assets/sights/`), after reference photos that Christian has approved, with a contact sheet per city — NFR-8 *(done 2026-12-10: all 12, approved by Christian; the credits wait for D1)*
- [x] `src/content/schema.ts`, `src/rules/types.ts`, `src/rules/queries.ts`, `tests/content/questions.test.ts` — D1: `pictures` and `picture?`, rejection tests (unknown picture, unused picture, not 3, bad path, `picture` on a sight question), and `nextQuestion` gives the picture, or the sight's polaroid for a sight question. Thomas agrees first — the picture link
- [x] `content/questions/copenhagen.json`, `paris.json` — add the 3 `pictures` and the `picture` links — D1
- [x] `tests/content/questions.test.ts`, `tests/rules/work.test.ts` — replace the two empty-folder tests. Add one test per shipped city: the file loads, and each sight answer appears in the sight's fact — FR-16
- [x] `README.md` — content and credits sections

**Acceptance Criteria:**
- Given each shipped city, when content loads, then the schema accepts its file, and the city has work only once its city day has been spent (Decision C).
- Given each sight question, then its correct option appears in the `fact` of its `sightId`.
- Given each city's review table, then it has 15 rows with both verdicts and a source. Every change after a check is re-checked by both agents and listed. All 15 Christian boxes are ticked in the merged commit.
- Given each city's file, then it has 3 pictures, each used by at least one question and present in `public/assets/quiz/`; each sight question shows its sight's polaroid; and the schema rejects any break of D1.
- Given each picture, then it has a source, author, licence and alt text, and a contact sheet goes in the PR for Thomas.
- Given D2, then no commit on `main` has a question file without 5.3's shift screen.

## Implementation Notes

- **2026-12-08, session 1 (Christian, Claude Code Opus 5.5):** this session covers only Tokyo's questions and review table (the first two tasks, for Tokyo). The other tasks wait: D1 (the picture field) needs Thomas's agreement and #146, whose schema is not on this branch; the drawings need reference photos approved by Christian; London follows Tokyo (Decision S order). Claude drafts the questions itself, as for Copenhagen, and the two checkers are subagents; bmad-build's single implementation subagent is not used, because the work needs Christian's changes between rounds.
- **2026-12-08, session 1, result:** Tokyo questions and review table done (4 rounds of two-agent checks; Christian replaced the two animal questions twice). Christian's row check pending; London next.
- **2026-12-08, session 1, London:** London questions and review table done (3 rounds of two-agent checks; Christian replaced q05, q10 and q14 before the check). Christian's row check pending (#154).
- **2026-12-10, quiz pictures (Christian, Claude Code Opus 5.5):** all 12 drawings are in `public/assets/quiz/` on `story-5-2-copenhagen-paris`. Copenhagen came first. Paris, Tokyo and London were drawn in parallel sessions, one worktree each, and merged afterwards. Claude's own first drafts were rejected by Christian. The approved pictures were made by one design subagent per picture. The process, the brief and the lessons are in `tools/sight-drawings/QUIZ-PICTURES.md` (#177). Each script credits its reference photo in a comment at the top. Decisions taken by Christian on 2026-12-10:
  - **B — the picture is shown with the question, before the player answers.** A picture may hint at the answer, and that is accepted. This is input to 5.3's quiz screen.
  - **Copenhagen deer:** drawn after a photo of one fallow buck in Margam Deer Park by Mick Lobb (CC BY-SA 2.0). It replaced the first reference photo, with several deer, which gave a weak drawing.
  - **`london-ravens.svg` may be up to 80 KB.** The guideline is about 60 KB; the extra size lets the birds be dark. The final file is 79.6 KB (#178).
  - **The Shard in `london-borough-market.svg` is drawn as the finished building,** without the crane and scaffolding in the reference photo (#178).
  - Still open: the licence for the drawings themselves, since the reference photos have different licences (CC BY, CC BY-SA). It goes with the D1 credits (#176).

## Spec Change Log

## Review Triage Log

Not filled in here. The findings per city are in the review tables in `.docs/content-review/story-5-2-*-questions.md` and in the PR reviews. Status set to `done` and the tasks ticked on 2026-12-12 after a check against `main` (`a2b72ed`): the four question files and their review tables, `pictures`/`picture` in the schema and `nextQuestion`, the three pictures in Copenhagen and Paris, the per-city tests ("FR-16 has each sight answer in that sight's fact") and the README content and credits sections exist (retrospective #185, X5).

## Verification

**Commands:**
- `npm test` — expected: green, with the two empty-folder tests replaced
- `npm run lint && npm run build` — expected: no errors

**Manual checks:**
- Each review table: every row ticked by Christian. Thomas's PR review is recorded separately.
- The contact sheet of each city's pictures shows one line style, matching the polaroids.

## AI Involvement

Spec drafted by Claude Code (Opus 5.5) for Christian on 2026-12-08, from the epics, the 5.1 spec (#143/#146), Decision T and the 2026-12-07 session log. Claude found the merge risk in D2 while reading 5.1's `stuckPrompt` and `evaluateEnd`. Christian decided D1–D4 on 2026-12-08, choosing against Claude's recommendation on D3 (Claude had suggested reusing the polaroids). On 2026-12-10 Christian revised D3 to reuse the polaroids, and Thomas approved it on #140. Claude recommended taking the sight pictures from `sights.json` rather than copying them into the question files (3 entries instead of 5 in D1), and Christian chose that.
