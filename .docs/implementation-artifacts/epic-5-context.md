# Epic 5 Context: Work

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Let the player turn spare days into money by working trivia shifts. This is the extension's planned answer to "time against money", and it is what makes long-haul destinations such as Tokyo reachable without running out of money. A journey that reaches the goal also gets a rank title by stamp count. Work is batch 1 of the final week. It covers only four cities (Copenhagen, Paris, Tokyo, London, shipped in that order), because every question must pass a strict content-quality process. Batch 2 (Rome, Istanbul, New York, Sydney) was later merged as the buffer item below (#181, 2026-12-11), so all eight cities have work. Work is built on top of the tagged `v1.0-core` edition (core plus autosave), so the core that passed the playtest is not changed by it. It is merged only if it is green and reviewed by Saturday 12 December. Otherwise `v1.0-core` is submitted. The team does not claim that Work fixes the failed "players feel the clock" playtest metric. That metric stays an open finding.

## Stories

- Story 5.1: Shift and question sequence rules
- Story 5.2: Trivia content, batch 1 (Copenhagen, Paris, Tokyo, London)
- Story 5.3: Work shift UI, rank titles and transport icons

## Requirements & Constraints

- **Shift:** work is possible only at the current destination, after a city day there in this journey. A shift costs 1 day and pays €24 per correct answer. There are no accommodation tiers this time, so every shift has 5 questions (max €120). Questions are multiple choice with 4 options and one correct answer, and the correct answer is shown after each question.
- **No shift is offered** when days remaining is 0 or when fewer questions remain than a full shift needs. Partial shifts are never offered.
- **Work only where content is ready:** a destination has work only if its full 15-question sequence is merged and reviewed. Other destinations have no work, and the game says so. The content schema must allow a destination without questions.
- **Question sequence:** exactly 15 questions per destination with work, in a fixed order (3 shifts). 2 of them are about the destination's sights, and their answers appear in those sights' facts. Each question is asked at most once per journey, and the next shift continues where the last one stopped. When the sequence is used up, the game says there is no more work there.
- **End rules (strict reading):** a journey is not "stranded" while a shift is available here and now (city day here, enough questions left, days remaining > 0). A city day that would only unlock a shift later does not count. "Out of days" also requires that no shift is available. Every shift uses a day and questions, so a journey always ends. Core end behaviour must stay unchanged when no shift is available.
- **Rank title:** shown only on the journey summary of a journey that reaches the goal: 5 stamps → "Tourist", 6 → "Globetrotter", 7–8 → "Worldbound" (`config.worldboundStamps`). A journey without the goal (including call home) shows no title. It is shown as text, never during play, and changes no rule. The balance test with Work in all eight cities (#148, 2026-12-12) found that 8 stamps cannot be reached at €24 a shift, but 7 can; Thomas approved moving Worldbound to 7 (option D).
- **Content quality for trivia (per city):** an AI agent drafts the questions. Two independent AI fact-check agents then check every question without seeing each other's verdicts. A committed review table has one row per question: question, correct answer, source link and both verdicts. Christian checks every row, and the content PR is reviewed independently by Thomas on GitHub. Keep what the agents flag and what Christian corrects as evidence. Questions are also checked for stereotypes, with extra care for Tokyo.
- **Pictures:** 3 new drawings per city (local food, a local animal and one more local motif that is not one of the city's sights), all in one illustrated style; the 2 sight questions reuse the city's sight polaroids (spec 5.2 D3, revised 2026-12-10 and approved by Thomas on #140; #157). They follow the same source and licence rules as photos: freely licensed or AI-generated, with source, author and licence recorded, and never copied from ordinary web pages.
- All text is in English. Determinism holds: no randomness, and the same actions always give the same result. Rules are testable without a browser, and tests are named by FR id (FR-15, FR-16, FR-25). Content lives in data files, and tests use small fixture sequences.

## Technical Decisions

- One new action in the closed action union: `answerQuestion({ choice })`, one answer at a time (spec 5.1 as changed after Christian's review, #143, #146). An open shift blocks travel, city day and call home with `SHIFT_IN_PROGRESS`. All state changes go through `apply`, which still evaluates the end rules after every successful action (and waits while a shift is open).
- `evaluateEnd` gains the shift check (the same internal check that the shift query and `apply` use) in both the stranded rule and the out-of-days rule.
- The UI reads shift availability and reasons from pure queries in `queries.ts` and never computes them itself. Every new rejection gets a new `ReasonCode` member with copy in `copy.ts`. Adding a member also means updating the Rules API listing in the architecture spine.
- Game state gains `questionsUsed` per destination (FR-16) and `lastAnswer`. A shift is open while the questions used there are not a whole number of shifts (`shiftOpen.ts`). Money and days stay whole numbers. The first answer of a shift counts the day, and every answer pays at once (`payPerCorrect` when right).
- Questions are stored as `content/questions/*.json`, validated by zod in `src/content/schema.ts` and keyed by stable kebab-case ids. Rules take `Content` as an argument.
- The rank title comes from a rules query over the final state.
- Autosave (6.1) saves after every committed action. A reload during a shift resumes at the next question.

## UX & Interaction Patterns

- After a city day here, the city-day card becomes the "Work a shift" offer ("1 day · 5 questions · up to €120", "No stay cost on a work day"). "Start a shift" begins the shift at once, and a link "Plan another day · {price}" opens City day.
- The shift screen shows one question at a time, with progress dots (icon plus text), an earnings pill and answer feedback ("Correct! +{pay}" / "Not this time · +€0"). The other answers lock after a choice. A sight question can say "You saw this in your album". The status chips do not change until the shift result.
- Shift result: payout, money before → after, Day X → Y, an unlock line ("{target} ({price}) is now within reach." shown solid, or "{gap} to go for {target}" shown dashed) and "Work left in {city}: …". Back during a shift does nothing, and back from the result goes to the Map.
- The unavailable reasons use the existing `work.unavailable` strings. Story 5.3 adds a new "no work in this city" string and the rank-title strings to EXPERIENCE.md, and updates the UJ-3 flow to two shifts.
- No timers, countdowns or casino-style rewards. Targets are at least 44 px, information is never shown by colour alone, and the layout works at 375 px.
- Transport icons (plane, train, bus) are one shared set in the polaroid illustration style. They are made first, as the style test for the 5.2 pictures.

## Cross-Story Dependencies

- 5.1 (rules, schema, fixtures) comes before 5.2's content validation and 5.3's UI. UJ-3 (Tokyo, two shifts) is checked by a rules test with a test sequence until Tokyo's real content is merged.
- 5.3's transport icons set the illustrated style that 5.2's pictures must follow.
- 5.2 ships one city at a time. Each city gets work only once its sequence is merged.
- Depends on 6.1 (autosave) and the `v1.0-core` tag being done first.
- Buffer, only with a new confirmation from Thomas: batch 2 (Rome, Istanbul, New York, Sydney) uses the same kit and is merged only after batch 1. It is cut automatically if the core, 6.1, batch 1 or the required documentation is not finished. Delivered: Thomas reviewed and approved it, and it was merged after batch 1 (#161) in #181 on 2026-12-11.
