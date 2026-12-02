# Playtest plan (Story 4.4)

**Status:** prepared by Claude Code for Thomas (2026-11-28) and revised after Christian's review of #109 (2026-11-29). **No human playtest has been run yet.** Story 4.4 is shared (Thomas and Christian, #11). The counting rules below were proposed by Christian in that review; **both confirm them before the first session** (tick the box in `playtest-report.md`; Christian confirmed them on #109, 2026-11-29, and Thomas on #134, 2026-11-30), so SM-2 and SM-2b are never interpreted after the results are known. **The playtest build (Story 4.6, #136) is optional support.** The approved paper protocol below is what counts, and it is enough on its own. The build is used only if #136 is merged and checked on a real phone by Wed 2 December; otherwise the playtest runs on paper only (Thomas's clarification on #135).

## Facilitator card (read this on your phone during the session)

Everything you say aloud (steps 2, 3, 4, 5 and 8) is read in **Norwegian**, from the table in "Language" below. The English here is the source.

1. Build running, `git status` clean, commit written on the sheet. Test page opens on one phone. **With the playtest build:** on Setup choose P_, whose phone, the phone kind and the browser, then hand over the phone.
2. Ask: "Have you seen or played Worldbound before?" **Yes → thank them, do not test** (find another player).
3. Read the consent line (below). **No → stop.**
4. Read the script word for word, start the timer, then stay silent.
5. Asked about the game → say only: **"What would you try?"** (not help; say it at most once per screen).
6. Anything else you say about a button, a rule or the goal **is help**: write it down.
7. Watch the clock: **no progress on the same screen for 3 minutes → stop, "not finished"**. The player asks to stop → "not finished". **25 minutes in total → stop.**
8. At the end screen: ask the questions **in the order below** (goal first, then SM-2b word for word).
9. Fill in the sheet before the next player. **With the playtest build:** tap "New journey" on the summary, check the export against what you saw, copy the Players row, then tap "Delete and finish".

## What the playtest decides (epics.md, Story 4.4; PRD §7)

| Measure | Pass | Counts |
|---|---|---|
| **SM-2** A first-time player can finish a journey | **≥ 4 of 5** finish **without help** | A player **finished** when they reach the Journey summary with **any** outcome (goal reached, goal not reached at home, called home, or failed away from home), with no help with the game. |
| **SM-2b** Players feel the clock | **≥ 3 of 5** answer **yes** | All 5 players are asked, including those who did not finish. "Don't know" counts as **no**. The answer is written down word for word. |

Also reported, next to SM-2 (not a pass/fail measure): **how many reached the goal** (5 stamps, home on time), so a pass on "finished" cannot hide that nobody reached the goal.

**If SM-2b fails, the §9.3 lever:** run the balance test (SM-3) with 21 days on the frozen commit; adopt 21 days if SM-3 holds, otherwise keep 30 and try slower routes. Log the decision (Decision J). Readiness: on 2026-11-28 the balance test passed with `totalDays` 30 and 21 on the content of that day (4/4 both; a scratch run, commit not recorded). **Run it again on the frozen commit before deciding:**

```sh
# content/config.json: "totalDays": 21 (do not commit), then
npx vitest run tests/balance
git checkout -- content/config.json
```

Adopting 21 days is a content change in `content/config.json` (Christian's area), decided by both.

**If SM-2 fails:** one GitHub issue per screen where a player stopped (approved by both before it is created, CLAUDE.md), fix them, then a new test with **new** players. No new features until it passes (SM-C1).

## Counting rules (decided before the test)

| Situation | Counts as |
|---|---|
| Reaches the Journey summary, no help with the game | **finished** |
| Asks to stop | **not finished** (note the screen) |
| No progress on the same screen for 3 minutes | **not finished** (note the screen) |
| 25 minutes in total without reaching the end | **not finished** |
| Any help that names a button, a rule or the goal, reads a button aloud, or points | **help given**: **not finished without help**, even if they reach the end |
| "What would you try?" once per screen | **not help** |
| Help outside the game (phone, Wi-Fi, zoom) | **not help**; note it |
| The journey ends because of a bug or a crash | **not finished**; note it and open an issue for the bug |
| An action the game does not allow (a greyed-out route, a city day they cannot afford) | **not help, not a failure**: note what they tried and whether the reason on screen was enough |
| The playtest build fails (a crash in the record or the export) | **discard** the session, note why, and replace the player. Only an error in the record or the export justifies this. An error in the game itself is **not finished**, as above, and stays in the results, also in the playtest build. |
| **Invalid session:** Wi-Fi drops, the phone locks and the game reloads, an accidental reload (no save in the core, Decision L, so the journey is lost), the player has to leave | **discard** the session, note why, and **replace the player**. A discarded session is not one of the five. |

SM-2b counts the spoken answer, not the record. A difference between them is reported as a finding.

## When to run it

- **Needed on `main`:** Story 2.4 City day (#91, with #111 for #92), Story 3.3 Journey summary (#101) and **Story 3.2** Call home and Can't-continue (#114). Without 3.2 a player who runs out of money (UJ-2: Rome with €20) cannot go on, and would count as "not finished" because of a missing screen, not the game.
- **Nice to have:** Story 2.5 Passport and album (#124).
- **Planned:** 3–5 December (sprint plan), on the `main` build. All the needed PRs are merged (30.11). **Freeze that commit** for all five players.
- **If 3.2 is not on `main` in time:** postpone; do not run without it. Running without 3.2 would measure a missing screen.

## Setup

- **Build:** on a laptop, at the frozen commit with a clean `git status`:

  ```sh
  npm ci && npm run build && npm run preview -- --host --port 4173 --strictPort
  ```

  The phones open `http://<laptop-ip>:4173`. **Record the tested commit:** `git rev-parse --short HEAD` gives the hash and `git status --short` must print nothing. Write the hash on every sheet and in the report; all five players use the same one.
- **Or, with the playtest build** (only if #136 is merged and checked on a real phone): `npm ci && npm run build:playtest && npm run preview:playtest` at the frozen tag `playtest-v1`. The laptop prints the address with a token (`http://<laptop-ip>:4174/?k=…`): open exactly that address on the phone. Records are saved in `~/Documents/Worldbound-playtest/records/`, outside the repository. Write the tag and the commit on every sheet; Setup and Export show the commit too.
- **Network:** campus networks and eduroam often block traffic between devices. **Test from one phone the day before**, on the same network. **Fallback:** a hotspot from the laptop or a phone, with the laptop and the test phone on it.
- **Phones:** the players' own phones if possible (any current iOS or Android browser). Alternative: the facilitator's phone with the playtest build. For each player, note whose phone was used (own or facilitator's), the kind (iPhone / Android) and the browser, **not** the model.
- **Players:** 5 people who have not seen or played Worldbound, ideally not programmers. Invite them with the message below.
- **One facilitator** (Thomas or Christian) and, if possible, one note-taker. Nothing is recorded but the notes: no audio, no video, no screenshots of the player.

## Preparing the phone (Story 4.6)

The first point applies to every phone; the rest apply to the facilitator's phone, and are asked of the player only where they agree.

- **A new private tab for every player.** It starts with no intro flag, no stored name and no form history, and closing it removes them. In a normal tab the intro flag (`worldbound.introSeen`) would make players 2–5 skip the intro.
- **Predictive text off.** The keyboard can learn the previous player's name even with `autoComplete="off"`.
- **Auto-lock off, the charger on and Do Not Disturb on**, so the screen does not lock and the tab is not reloaded.
- **Guided Access (iPhone) or app pinning (Android)**, so the player cannot leave the browser by accident.
- **Network:** the laptop and the phone on the same network, checked the day before. If eduroam blocks traffic between devices, the fallback is the phone's own hotspot with the laptop connected to it.

## Language: what is said aloud is in Norwegian (approved by both on #131, 2026-11-30)

The players are expected to speak Norwegian. The game itself stays in English (the recruitment message says so). Everything the facilitator says aloud is read in **Norwegian**, from the fixed wording below, the same for all five players. The English wording in this plan stays the source, so the Norwegian is a translation of it, not a new question. "Word for word" (SM-2b) means word for word in the Norwegian below. Answers are written down word for word in Norwegian; the report notes that the questions were asked in Norwegian. If a player has trouble with the English in the game, note it as a finding (not help).

| English (source) | Norwegian (read aloud) |
|---|---|
| "Have you seen or played Worldbound before?" | «Har du sett eller spilt Worldbound før?» |
| Consent line | «Vi tester spillet, ikke deg. Du kan stoppe når som helst uten å si hvorfor. Vi skriver ned hva som skjer på skjermen og svarene dine, men ikke navnet ditt. Er det greit?» |
| Script | «Dette er et reisespill. Spill én reise fra starten til spillet sier at den er over. Tenk gjerne høyt. Vi hjelper deg ikke og svarer ikke på spørsmål om spillet før du er ferdig.» |
| "You are player number P_. You can ask to be left out later by giving the number." (every player, after the consent line) | «Du er spiller nummer P_. Du kan be om å bli tatt ut senere ved å oppgi nummeret.» |
| "The game itself records which routes you choose, but not your name. It stays only on the facilitator's laptop and is deleted when the report is written." (only with the playtest build) | «Spillet registrerer selv hvilke ruter du velger, men ikke navnet ditt. Det havner bare på testlederens maskin og slettes når rapporten er skrevet.» |
| "What would you try?" | «Hva ville du prøvd?» |
| 1. "What was the goal of the game?" | «Hva var målet med spillet?» |
| 2. SM-2b | «Valgte du minst én gang en raskere og dyrere (eller tregere og billigere) transportmåte på grunn av dagene?» — ja / nei / vet ikke (= nei). Etter et ja: «Når? Hvilken rute?» |
| 3. "Was anything confusing or hard to find?" | «Var noe forvirrende eller vanskelig å finne?» |
| 4. "How much did you want to play again?" | «Hvor gjerne ville du spilt igjen?» 1 (ikke i det hele tatt) – 5 (veldig gjerne) |

## Recruitment message (Norwegian, ready to send)

Drafted by Claude Code for Thomas (2026-11-30); both approve it before it is sent. Fill in the times and the place. It tells the players that the game is in English, as the Language section above expects.

> Hei! Vi er to studenter i IBE160 ved Høgskolen i Molde som har laget et lite reisespill i nettleseren, Worldbound: Nomad. Vi ser etter fem personer som aldri har sett eller spilt det, og som vil prøve det én gang på sin egen mobil mellom 3. og 5. desember. Det tar omtrent 30 minutter. Spillet er på engelsk, men vi snakker norsk med deg. Vi tester spillet, ikke deg: vi noterer bare hva som skjer på skjermen og svarene dine, ikke navnet ditt, og du kan stoppe når som helst. Passer det for deg? Svar med hvilket tidspunkt som passer: [tidspunkter] på [sted].

## Consent and privacy (read aloud before starting)

> "We are testing the game, not you. You can stop at any time without giving a reason. We write down what happens on the screen and your answers, but not your name. Is that okay?"

- In the repository players are **P1–P5** only: no names, initials, dates of birth or phone models. The facilitator keeps no list that links P1–P5 to people.
- The paper or phone notes stay with the facilitator and are deleted once the report is written. Raw notes are not committed.
- A player who says no, or later asks to be left out, is not tested or is removed from the report.
- After the consent line, every player is told: "You are player number P_. You can ask to be left out later by giving the number." **With the playtest build**, also: "The game itself records which routes you choose, but not your name. It stays only on the facilitator's laptop and is deleted when the report is written." (Norwegian in "Language" below.)
- The record is never called anonymous: the facilitator can link a P-number to a person until the report is written.
- The record is deleted from the phone after each session ("Delete and finish"), and the record files on the laptop when the report is written. The raw JSON is never committed.

## Script (read aloud, then stay silent)

> "This is a travel game. Play one journey from the start until the game says it is over. Think aloud if you like. We will not help or answer questions about the game until you are done."

## After the journey (ask in this order)

1. "What was the goal of the game?" (free answer; did they understand it?) — asked **before** SM-2b, so the yes/no question does not colour it.
2. **SM-2b (word for word):** "Did you at least once choose a faster and pricier (or slower and cheaper) transport mode because of the days?" — yes / no / don't know (= no). **After a yes:** "When? Which route?"
3. "Was anything confusing or hard to find?" (free answer)
4. "How much did you want to play again?" 1 (not at all) – 5 (very much).

## Observation sheet (one per player)

The field names are the same as in the report. Filled in on paper; printed sheets are always brought. The playtest build's record is a check, not the source: compare the game facts you saw with the export, and note any difference as a finding. Never correct the sheet silently.

| Field | Note |
|---|---|
| Player | P1 / P2 / P3 / P4 / P5 |
| Phone kind and browser | iPhone / Android · Safari / Chrome / … |
| Build (commit hash) | |
| Seen Worldbound before? | must be no |
| Start and end time | |
| Session valid? | yes / discarded (why) |
| Finished? | yes / no |
| Help given | none / what was said, on which screen |
| Finished without help? | yes / no |
| Where it stopped (if not finished) | screen, and what happened |
| Outcome | goal reached / goal not reached at home / called home / failed (out of days / stranded) |
| Stamps, days used, money left | from the Journey summary |
| Transport per leg | e.g. Bergen→Copenhagen bus, Copenhagen→Paris train, … |
| Actions not allowed (what they tried) | e.g. tapped a greyed-out route; was the reason enough? |
| Moments of hesitation | screen, what happened |
| Bugs or layout problems | |
| Q1 goal understood | answer |
| SM-2b answer (word for word) | yes / no; when, which route |
| Q3 confusing | answer |
| Q4 play again (1–5) | |

## Report

Fill in `.docs/test-report/playtest-report.md` (template next to this file) the same day. Findings that are about understanding (a player did not get something) are the most important result:

- **A bug:** one GitHub issue, label `bug`.
- **A UX problem seen with at least 2 players:** one GitHub issue. Check for duplicates first.
- **Issues are listed in the report first and created only once both have approved the list** (CLAUDE.md; Story 4.4 is shared, #11).

## Already covered automatically (not a substitute)

The e2e tests added in #95 (`journeys.spec.ts`, `pre-playtest.spec.ts`, `accessibility.spec.ts`; on `main` once #95 is merged) play UJ-1, an early return, the 30-day limit, the last days with the Decision M warning, UJ-2 up to Rome, a reload (no save, Decision L), a second journey, keyboard-only play, reduced motion and dark mode at 375 × 812. They show that the screens work; they cannot show whether a first-time player understands them, which is what the playtest is for. The FR → test map (`fr-test-map.md`) links here: this report is the evidence for SM-2 and SM-2b.
