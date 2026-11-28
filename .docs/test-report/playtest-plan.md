# Playtest plan (Story 4.4)

**Status:** prepared 2026-11-28 by Claude Code for Thomas; **no human playtest has been run yet.** Story 4.4 is shared (Thomas and Christian, #11).

## What the playtest decides (epics.md, Story 4.4; PRD §7, §9.3)

| Measure | Pass | Source |
|---|---|---|
| **SM-2** A first-time player can finish | ≥ 4 of 5 finish one journey on a phone **without help** | PRD §7 |
| **SM-2b** Players feel the clock | ≥ 3 of 5 answer yes to the SM-2b question | PRD §7 |
| **§9.3 lever** | If SM-2b fails: run the balance test (SM-3) with 21 days; adopt 21 days if SM-3 holds, otherwise keep 30 and try slower routes. Log the decision (Decision J) | PRD §9.3 |

**Lever readiness (checked 2026-11-28):** the balance test (`tests/balance/`) passes with `totalDays` 30 and with 21 on today's content (4/4 both; a scratch run with `content/config.json` set to 21, not committed). Adopting 21 days would be a content change in `content/config.json` (Christian's area), decided by both.

## When to run it

**Not before the core can be finished by every route.** As of 2026-11-28:
- **Needed:** City day and Day complete (#91, waiting for #92) and the Journey summary (#101).
- **Strongly needed:** Call home and Can't-continue (Story 3.2). Without them a player who runs out of money (UJ-2: Rome with €20) cannot go on or finish, and would count as "not finished" because of a missing screen, not the game.
- **Nice to have:** Passport and album (Story 2.5).

Run it on the `main` build once 2.4, 3.3 and 3.2 are merged, and freeze that commit for all five players.

## Setup

- **Build:** `npm ci && npm run build && npm run preview -- --host` on a laptop; the phones open `http://<laptop-ip>:4173` on the same Wi-Fi. Record the commit hash.
- **Phones:** the players' own phones if possible (any current iOS or Android browser); note model and browser.
- **Players:** 5 people who have not seen the game, ideally not programmers. Before starting: "We are testing the game, not you. You can stop at any time. We note what happens on the screen and your answers, not your name." Ask for a first name or initials only.
- **One facilitator** (Thomas or Christian) and, if possible, one note-taker. Nothing is recorded but the notes.

## Script (read aloud, then stay silent)

> "This is a travel game. Play one journey from the start until the game says it is over. Think aloud if you like. We will not help or answer questions about the game until you are done."

- Do **not** explain rules, buttons or the goal. If the player asks, say: "What would you try?"
- If the player is stuck for 2 minutes and asks to stop, note it as **not finished** and the screen where it happened.
- Help only with things outside the game (phone, Wi-Fi). Note any such help.

**Finished** means: the player reaches the end screen (any outcome: goal reached, not reached or failed) without help with the game. *Assumption to confirm by the team:* SM-2 counts every outcome as finished, since it measures whether a first-time player *can* play a journey through.

## After the journey (ask in this order)

1. **SM-2b (word for word):** "Did you at least once choose a faster and pricier (or slower and cheaper) transport mode because of the days?" — yes / no.
2. "What was the goal of the game?" (free answer; did they understand it?)
3. "Was anything confusing or hard to find?" (free answer)
4. "How much did you want to play again?" 1 (not at all) – 5 (very much).

## Observation sheet (one per player)

| Field | Note |
|---|---|
| Player (initials), phone and browser | |
| Commit / build | |
| Start and end time | |
| Finished without help? | yes / no (and where it stopped) |
| Outcome | goal reached / not reached / failed (reason) |
| Stamps, days used, money left | from the summary |
| Help given (outside the game) | |
| Moments of hesitation (screen and what happened) | |
| Bugs or layout problems | |
| SM-2b answer | yes / no |
| Q2–Q4 answers | |

## Report

Fill in `.docs/test-report/playtest-report.md` (template next to this file) the same day: the table of five players, SM-2 and SM-2b results against the thresholds, the lever decision if SM-2b fails, and a GitHub issue for every bug found (`gh issue create`, label `bug`).

## Already covered automatically (not a substitute)

The e2e tests in #95 (`journeys.spec.ts`, `pre-playtest.spec.ts`, `accessibility.spec.ts`) play UJ-1, an early return, the 30-day limit, the last days with the Decision M warning, UJ-2 up to Rome, a reload (no save, Decision L), a second journey, keyboard-only play, reduced motion and dark mode at 375 × 812. They show that the screens work; they cannot show whether a first-time player understands them, which is what the playtest is for.
