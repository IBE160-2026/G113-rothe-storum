---
title: "WORLDBOUND: NOMAD — PRD"
status: final
created: 2026-10-12
updated: 2026-12-07
---

# PRD: WORLDBOUND: NOMAD

## 0. Document Purpose

This PRD turns the revised product brief (`.docs/planning-artifacts/briefs/brief-worldbound-nomad-2026-09-15/brief.md`, updated 2026-10-13, commit 856b16a) into requirements that UX (`bmad-ux`), Architecture (`bmad-architecture`), and epics and stories (`bmad-create-epics-and-stories`) can build on directly. It is written for the two-person team, the instructor, and the AI agents that will design, implement, and test the game.

Vocabulary is anchored in the Glossary (§3); every requirement uses those terms exactly. Features (§4) are grouped, with functional requirements numbered globally (FR-1 …) and a testable consequence list under each. Every feature is marked **[CORE]** (MVP core) or **[EXT]** (MVP extension). Assumptions are tagged inline as `[ASSUMPTION]` and indexed in §12. Balancing numbers and the route network live in `addendum.md`; this PRD states the rules, the addendum states the values.

## 1. Vision

WORLDBOUND: NOMAD is a browser-based travel and decision game. The player leaves Bergen with €1,500 and 30 days, travels between world destinations, and has to collect at least five passport stamps and make it home before time runs out. Every choice trades time against money: the plane is fast and expensive, the bus is cheap and slow, London drains the budget faster than Istanbul, every sight is a choice between a memory and the next ticket, and a day spent working is a day not spent travelling.

The game is short, replayable, and played on the phone the player already carries — no install, no account. A journey takes one sitting: in the core, a journey is not saved, so closing the tab ends it (save and resume is [EXT], FR-20; §9.7, Decision L). Decision S (§9.11) moves save and resume ahead of Work into `v1.0-core`, so a reload or a closed tab no longer ends the journey there. Losing is possible but rarely brutal: running out of money is a crisis, not game over. In the core, the way out is to call home, at a price; the MVP extension adds work and budget accommodation.

NOMAD is also the vehicle for a research goal: examining how AI agents perform across a full development cycle under human control. That goal shapes how the game is built — small, deterministic, testable rules; content as reviewable data; traceable Git history — but never at the expense of the game being a real game.

### 1.1 Inspiration, Not a Copy

NOMAD is inspired by the Swedish Backpacker series (PC 1995–2006; mobile by Qiiwi Games, 2017). Several ideas come from that tradition: earning travel money by answering questions at work, a passport stamp per city, a daily cost of staying somewhere, starting and ending the journey at home, and calling home when the money runs out. NOMAD's own design, and all its code, art, text and content, are independent (addendum: Inspiration vs. copying). The Backpacker name is used only in planning documents to make the comparison traceable; the game and the README say "inspired by classic travel games" and never use another game's name, logo, art, questions or text.

| | Backpacker | NOMAD |
|---|---|---|
| Goal | Circle the world in the shortest time, or collect job certificates (PC) | Collect 5 stamps and be home in Bergen within a fixed 30 days |
| Clock | A race: the faster, the better | A fixed budget of days: what can you make of them? |
| Out of money | Call home: the family may send money, or you are sent home and lose (PC 1995); sleep in the street with less energy (mobile) | Call home always works: it costs 7 days and one stamp, no money, but the goal is not reached |
| Work | Jobs tied to quiz questions; more correct answers pay more | [EXT] A shift costs 1 day; each destination has a finite, non-repeating sequence of 15 questions |
| Places | 70–100 destinations (PC), 69 cities (mobile) | 8 destinations: Europe as a plane/train/bus hub, three far goals by plane |
| Rewards | Job certificates (PC); stamps, mementos, minigames (mobile) | Stamps and a photo album of chosen sights |
| Business model | Mobile: ads, coin purchases, paid subscription to skip waiting | None: no ads, purchases or accounts (§8) |

The finite question sequence also answers the most common complaint about the mobile Backpacker: that questions repeat. Sources and confidence: competitive research 2026-11-16, sections 1 and 4 (`.docs/planning-artifacts/research/competitive-travel-game-benchmarks-2026-11-16/research.md`).

## 2. Target User

### 2.1 Jobs To Be Done

- **Functional:** play a complete, meaningful game in short sessions on a phone, without installing anything.
- **Emotional:** feel the tension of a real backpacking trip — stretching a budget, making a risky call, getting home just in time.
- **Self-expression:** plan *my* route; two players should take different journeys and compare them.
- **Learning (light):** pick up a few facts about the places visited, without the game feeling like a school quiz.

### 2.2 Primary Player

A young, budget-conscious traveler (roughly 18–30) who plays in a mobile browser — often in short gaps such as a bus ride. Screens, controls, text length, and session length are designed for this player first. PC and tablet must work, but mobile is the reference device.

### 2.3 Non-Users (v1)

- Players looking for multiplayer, competition, or leaderboards.
- Players looking for a realistic travel planner or real-world price data — prices are game values, not facts.
- Players who need an interface in another language — v1 is English only.

### 2.4 Key User Journeys

All three journeys are illustrative `[ASSUMPTION]` — written by the PM agent from the brief. Their numbers were checked against the addendum: UJ-1 and UJ-2 by the instructor (2026-11-12) and all three again on 2026-11-13, when UJ-3 was corrected (§13). Prices remain addendum proposals.

- **UJ-1. Ingrid makes it home with five stamps.** **[CORE]**
  Ingrid, 22, a student in Bergen, opens the game on her phone on the bus. **Entry state:** first visit, no saved journey. She reads the one-screen intro (goal, 30 days, €1,500) and starts. On the map she sees eight destinations; Copenhagen is reachable by bus (€70, 2 days) or plane (€140, 1 day). She takes the bus, spends a city day there (€90), gets her first stamp, and reads the fact card. She takes the bus on to Paris, where she spends €37 on the Eiffel Tower and the Louvre and adds two photos to her album, then on to London, flies to Rome, takes the slow bus to Istanbul, and flies home after 16 days with €423 left. **Climax:** the journey summary shows five stamps, two photos, and "Goal reached". **Resolution:** she starts a new journey to try a route via New York.

- **UJ-2. Jonas calls home from Rome.** **[CORE]**
  Jonas, 19, flies straight from Bergen to New York (€350) and enjoys three city days there, then flies to Paris, takes the train to London, and flies to Rome. After his city day in Rome he has €20 left — not enough for any transport out. **Path:** the game shows that he cannot afford to travel; "Call home" is offered with its cost: 7 days of waiting and one stamp. He accepts. **Climax:** he lands in Bergen after 17 days; the summary shows three stamps (four minus one), "Called home", and "Goal not reached". **Resolution:** he understands what went wrong and starts again. **Edge case:** had he been on day 25, calling home would have taken him past day 30; the game would have told him the journey could not be completed and ended it as failed. [EXT] With Work, Rome has shifts (Story 5.2, batch 2): on day 11 the Call home sheet no longer opens by itself, so Jonas calls home himself, and on day 25 he is not stranded while a shift is available there (FR-13, Decision P). The day-25 stranded case is tested on real content without Rome's question file.

- **UJ-3. Amira works a shift in Tokyo.** **[EXT]**
  Amira, 24, has just spent a city day in Tokyo, visiting Senso-ji, and has €240 left; the plane to Sydney costs €300 and a city day there €85. **Path:** she works two five-question shifts, one day each. One question is about Senso-ji, which she already knows from her album. She gets four right in the first shift (€96) and all five in the second (€120). **Climax:** with €456 she flies to Sydney (€300) and arrives with €156 — enough for a city day (€85) and her Sydney stamp. **Resolution:** she travels on with fewer days left. **Edge case:** after three shifts the destination's 15 questions are used up; the game says there is no more work in Tokyo.
  **Delivered scope (2026-12-07):** Work batch 1 includes Tokyo (§9.2, Decision S), so Amira's journey can be played in the delivered game. Until Tokyo's question sequence is merged, its numbers are checked by a rules test with a test question sequence (Story 5.1).

## 3. Glossary

Terms are used exactly as defined. Quoted UI labels are the exact English strings the game shows.

- **Journey** — one complete game from start to end. A journey has one mode, one day counter, one money balance, and one set of stamps.
- **Mode** — the difficulty setting of a journey: **Explorer** (MVP core, the default) or **Nomad** (MVP extension, harder). A mode defines start money and number of days.
- **Home** — Bergen. Every journey starts and ends there. Home is not a destination, gives no stamp, and cannot be used as a stopover: travelling home always ends the journey (§9.5, Decision A).
- **Destination** — a city the player can visit. MVP core has 8; MVP extension adds 2. Each destination has a cost factor, a fact card, and (in MVP extension) a question sequence.
- **Route** — a connection between two places (home or destinations). A route offers one or more transport modes. Not every pair of places has a route.
- **Transport mode** — plane, train, or bus. On a given route, each transport mode has a price and a number of days.
- **Travel** — moving along a route with a chosen transport mode. Travel deducts the price and advances the day counter by the transport mode's days. No accommodation is paid while travelling.
- **Day counter** — days used in the journey, shown as "Day X of N", where X = days used + 1 (capped at N) and N is the mode's number of days. A new journey has 0 days used and shows "Day 1 of 30".
- **Days remaining** — the mode's number of days minus days used.
- **Money** — the player's balance in euros. Never below €0.
- **City day** — one day spent at a destination. A city day advances the day counter by 1 and costs the accommodation price, unless it ends with a night departure. During a city day the player may visit 0–2 sights.
- **Base accommodation price** — the game-wide price of accommodation for one city day before the cost factor.
- **Cost factor** — a per-destination multiplier for accommodation price.
- **Accommodation price** — base accommodation price × cost factor (× tier multiplier in MVP extension), rounded to whole euros; halves round up (€59.50 → €60).
- **Stamp** — awarded on the player's first city day at a destination. One stamp per destination per journey.
- **Goal** — at least 5 stamps and being home before days remaining run out.
- **Call home** — the emergency option when the player cannot afford any travel out of the current destination: a ticket home that costs 7 days and one stamp, but no money.
- **Journey summary** — the end screen: stamps, photo album, days used, money left, whether the goal was reached, and whether the player called home.
- **Fact card** — 2–3 sentences about a destination, shown on arrival.
- **Sight** — one of a destination's 2 attractions. A sight has a ticket price (€8–20), a photo, and a short fact. Visiting sights is optional.
- **Photo album** — the collection of sights visited in a journey: one photo and fact per sight, shown in the journey summary.
- **Accommodation tier** **[EXT]** — budget or comfort. Changes the accommodation price and the number of questions in a shift.
- **Shift** **[EXT]** — one work session at a destination: a number of trivia questions (3 or 5) that costs 1 day and pays per correct answer. A shift is not a city day: it gives no stamp and costs no accommodation.
- **Question sequence** **[EXT]** — the fixed, ordered list of 15 trivia questions belonging to a destination. Each shift takes the next questions in the sequence.
- **Night departure** **[EXT]** — a transport mode on selected routes that leaves at the end of a city day; that city day costs no accommodation, and the first night is spent travelling.
- **Saved journey** **[EXT]** — a journey in progress stored in the browser.
- **Rank title** **[EXT]** — the label on the journey summary of a journey that reaches the goal, by stamp count (FR-25).

## 4. Features

### 4.1 Start a Journey [CORE]

**Description:** The player starts a new journey from the start screen. A first-time player sees a one-screen intro explaining the goal, the days, and the money before the map. Realizes UJ-1.

#### FR-1: Start a new journey

The player can start a new journey in Explorer mode. Realizes UJ-1.

**Consequences (testable):**
- A new Explorer journey starts at home with €1,500, 0 days used, 30 days total, and 0 stamps.
- Starting a new journey discards any journey in progress after the player confirms. [EXT: applies once saved journeys exist]
- The player may enter an optional traveller name (max 14 characters) on the start screen. It is shown on the passport and in the journey summary; without a name, "Traveller" is shown. The name never affects the rules (§9.5, Decision D).

#### FR-2: First-time intro

The player sees a single intro screen before their first journey. Realizes UJ-1.

**Consequences (testable):**
- The intro states the goal (5 stamps, home within the days), the start money, and the number of days.
- The intro is shown before the first journey on a device and can be reopened from the menu. [ASSUMPTION: "first" detected via browser storage; if storage is unavailable, the intro is shown every time]

### 4.2 Map and Destinations [CORE]

**Description:** The map is the main screen. It shows home, the destinations, the player's position, and which destinations have stamps. Selecting a destination shows the routes from the current position to it. Europe is the hub, where plane, train, and bus compete on most routes; New York, Tokyo, and Sydney are far goals reached by plane. Realizes UJ-1, UJ-2.

#### FR-3: Show the map

The player can see home, all destinations, their current position, and their stamps on the map.

**Consequences (testable):**
- MVP core shows exactly home + 8 destinations: Copenhagen, Paris, London, Rome, Istanbul, New York, Tokyo, Sydney.
- Destinations with a stamp are visibly marked, and not by color alone.
- The day counter, days remaining, money, and stamp count are always visible on the map screen.

#### FR-4: Show routes from the current position

The player can see every route from the current position, with each transport mode's price and days.

**Consequences (testable):**
- Only routes defined in the route data are shown; places without a route from the current position cannot be selected as a travel target.
- Each transport mode shows its price in euros and its number of days.
- Transport modes the player cannot afford, or whose days exceed days remaining, are shown as unavailable with the reason.
- If, after a travel option, home can no longer be reached within the days remaining (shortest route home in days, ignoring money), the option shows a warning; it is not blocked.

#### FR-5: Show a fact card on arrival

The player sees the destination's fact card when arriving at a destination.

**Consequences (testable):**
- Each of the 8 core destinations has a fact card of 2–3 sentences in English.
- The fact card can be reopened while the player is at the destination.

### 4.3 Travel [CORE]

**Description:** Travel moves the player along a route. The choice between plane, train, and bus is the main time-versus-money decision. Travel to home ends the journey, so the game asks for confirmation. Realizes UJ-1, UJ-2.

#### FR-6: Travel along a route

The player can travel along a route from the current position using one of its transport modes.

**Consequences (testable):**
- Travel deducts exactly the transport mode's price and adds exactly its days to days used.
- After travel, the player's position is the route's other end.
- Travel is rejected when the price exceeds money or the days exceed days remaining; state is unchanged.

#### FR-7: Travel home ends the journey

The player can travel home, which ends the journey after confirmation.

**Consequences (testable):**
- Before travel home, the game shows the current stamp count and whether the goal will be reached, and asks for confirmation.
- Arriving home ends the journey and shows the journey summary (FR-14).

### 4.4 City Days and Money [CORE]

**Description:** Staying at a destination costs a city day: one day plus the accommodation price, which depends on the destination's cost factor. During the city day the player may visit sights (§4.5). Money can never go below zero; anything the player cannot afford is unavailable rather than allowed into debt. Realizes UJ-1, UJ-2.

#### FR-8: Spend a city day

The player can spend a city day at the current destination.

**Consequences (testable):**
- A city day deducts the accommodation price (base accommodation price × cost factor, rounded to whole euros, halves up) and adds 1 day to days used.
- A city day is unavailable when money is below the accommodation price or days remaining is 0.
- A city day is not possible at home (arriving home ends the journey).
- If, after the city day, home can no longer be reached within the days remaining (shortest route home in days, ignoring money; the same rule as FR-4), the city day shows a warning; it is not blocked (§9.8, Decision M).
- A city day is one rules action applied in a fixed order (§9.6, Decision F): (1) the accommodation price is deducted, 1 day is added to days used, and the stamp is awarded if this is the first city day at the destination (FR-10); (2) the chosen 0–2 sights are paid from the money left (FR-21); (3) the city day is over — the player travels on, calls home if offered, or spends another city day. No sight can be bought for a city day after it is over.
- The UI may let the player pick sights before confirming the day (nothing is charged until "End the day", EXPERIENCE.md → City day); the rules apply the order above when the day is confirmed. [EXT] When the city day ends with a night departure (FR-23), step 1 charges no accommodation.

#### FR-9: Money never goes below €0

**Consequences (testable):**
- No action in the game can result in money below €0.
- Every action whose cost exceeds money is shown as unavailable with the reason.

### 4.5 Sights and Photo Album [CORE]

**Description:** Each destination has 2 sights. During a city day the player may visit none, one, or both, paying the ticket for each. A visited sight adds its photo and fact to the photo album. Sights are optional and never required for the goal; they compete with travel for money. Realizes UJ-1, UJ-3.

#### FR-21: Visit sights

The player can visit 0–2 of the current destination's sights as part of a city day.

**Consequences (testable):**
- Visiting a sight deducts its ticket price; visiting sights adds no days beyond the city day itself.
- A sight is unavailable when the money left after the city day's accommodation price is below its ticket price.
- Each of the 8 core destinations has exactly 2 sights, each with a ticket price between €8 and €20, a photo, and a fact in English.

#### FR-22: Photo album

The player can view the photo album during the journey and in the journey summary.

**Consequences (testable):**
- Each visited sight appears in the photo album exactly once per journey, with its photo and fact.
- A sight already in the photo album cannot be chosen again as one of a city day's sights and does not count toward the 0–2 limit. The player can still open it for free to see its photo and fact again; this changes nothing in the journey: no money, no days, no stamp, no other reward (§9.6, Decision G).
- The photo album is empty at the start of a journey.

### 4.6 Stamps and Goal [CORE]

**Description:** A stamp is the proof of a visit. It requires at least one city day, so the player cannot collect stamps by passing through. Realizes UJ-1.

#### FR-10: Earn a stamp

The player earns a stamp on their first city day at a destination.

**Consequences (testable):**
- The first city day at a destination adds one stamp; later city days or later visits to the same destination add none.
- Home never gives a stamp.
- Arriving at a destination without spending a city day gives no stamp.

#### FR-11: Goal evaluation

The game evaluates the goal when the journey ends.

**Consequences (testable):**
- The goal is reached if and only if the player arrives home by travel with at least 5 stamps and days used ≤ the mode's days. A journey ended by call home never reaches the goal (Decision N).
- Stamps removed by call home (FR-12) are not counted.

### 4.7 Call Home [CORE]

**Description:** Call home is the safety net when money runs out. It always brings the player home, but costs a week of waiting and a stamp, so it is never better than buying a ticket. Realizes UJ-2.

#### FR-12: Call home

The player can call home when they cannot afford any travel out of the current destination.

**Consequences (testable):**
- Call home is offered if and only if the player is at a destination and money is below the cheapest transport mode on every route from it.
- The offer shows its cost before the player confirms: 7 days and one stamp, and that the journey then ends without the goal (Decision N).
- Call home adds 7 days to days used, removes one stamp (if the player has any), costs no money, and moves the player home.
- If 7 days exceed days remaining, call home cannot bring the player home in time; the game says so and the journey ends as failed with the reason "stranded" (FR-13).
- While call home is offered, it stays available until the player uses it or leaves the condition; declining it ("Not now") never removes it (EXPERIENCE.md → Call home sheet).
- The journey summary marks the journey as "Called home".
- Which stamp is removed does not affect the goal; the most recently earned stamp is removed. [ASSUMPTION]

### 4.8 Journey End and Summary [CORE]

**Description:** A journey always ends in exactly one way and always shows a summary. The player must never be stuck in a state with no available action. Realizes UJ-1, UJ-2.

#### FR-13: End the journey

**Consequences (testable):**
- The journey ends when the player arrives home (by travel or call home), or away from home in one of two cases (§9.6, Decision H):
  - **Stranded:** the player cannot afford any travel out of the current destination (FR-12) and call home does not fit days remaining. In the MVP core no action can raise money, so the journey ends at once, even if a city day is still affordable. [EXT] Once work exists, the journey is not stranded while a shift is available at the current destination (FR-15). A city day that would first unlock a shift does not count (§9.9, Decision P).
  - **Out of days:** the player has no available action: no affordable travel that fits days remaining, no affordable city day, no call home that fits days remaining, and [EXT] no available shift (§9.9, Decision P).
- A journey that ends away from home is failed, and the summary names the reason ("Stranded in {city} — no way home in time." or "Out of days in {city}.").
- When the journey ends, no further actions are possible except viewing the summary and starting a new journey.

#### FR-14: Journey summary

The player sees a journey summary when the journey ends.

**Consequences (testable):**
- The summary shows the traveller name, stamps (with destination names), the photo album, days used, money left, "Goal reached" or "Goal not reached", and "Called home" when relevant.
- The summary offers "New journey".

### 4.9 Work [EXT]

**Description:** Work turns days into money. A shift is a short trivia quiz in English; pay depends on correct answers. Each destination has a fixed sequence of 15 questions, so results are reproducible and testable, and work at one destination is limited. Realizes UJ-3.

#### FR-15: Work a shift

The player can work a shift at the current destination.

**Consequences (testable):**
- A shift presents the next 3 questions (budget tier) or 5 questions (comfort tier) from the destination's question sequence. Until accommodation tiers exist (§9.2), every shift presents 5 questions. The tier of the player's most recent city day at this destination applies. If that city day ended with a night departure (no tier chosen), the shift counts as budget tier (§9.5, Decision E).
- Work is offered only at a destination whose full question sequence (FR-16) is merged and reviewed (NFR-8). A destination without one has no work, and the game says so (§9.9, Decision O).
- Work is unavailable at a destination where the player has not spent a city day in this journey (§9.5, Decision C).
- Each question is multiple choice with 4 options and exactly one correct answer; the correct answer is shown after each question.
- A shift adds 1 day to days used and pays €24 per correct answer (example value — see addendum).
- A shift is unavailable when days remaining is 0, or when fewer questions remain in the sequence than the shift needs. [ASSUMPTION: a partial shift is not offered]

#### FR-16: Question sequence

**Consequences (testable):**
- Each destination with work (FR-15, Decision O) has exactly 15 questions in a fixed order; 2 of them are about the destination's sights, and their answers appear in those sights' facts.
- Within a journey, each question is asked at most once; the next shift starts where the previous one stopped.
- When the sequence is used up, the game states that there is no more work at that destination.

### 4.10 Accommodation Tiers [EXT]

**Description:** Two accommodation tiers replace the single core price: budget is cheaper, comfort costs more but gives longer, better-paid shifts. Realizes UJ-3.

#### FR-17: Choose an accommodation tier

The player chooses budget or comfort when spending a city day.

**Consequences (testable):**
- Budget and comfort each have a tier multiplier applied to the accommodation price (values in addendum).
- The chosen tier determines the shift length at that destination (FR-15).

### 4.11 Night Departures [EXT]

**Description:** Selected routes have a night departure — a night bus, night train, or overnight flight. Leaving on one ends the city day without paying accommodation, which saves money at the cost of a fixed, often pricier ticket.

#### FR-23: Leave on a night departure

The player can end a city day by leaving on a night departure from the current destination.

**Consequences (testable):**
- Only transport modes marked as night departures in the route data offer this option.
- The city day still costs 1 day and still gives the stamp and any sights visited; only its accommodation price is not charged.
- The night departure then deducts its price and adds its days minus 1, because the first night is spent travelling: a city day in Paris (days used 4 → 5) followed by the 1-day night train arrives in Rome with 5 days used; the 2-day Rome–Istanbul night bus adds 1 more day (§9.5, Decision E).

### 4.12 Nomad Mode [EXT]

#### FR-18: Choose a mode

The player can choose Explorer or Nomad when starting a journey.

**Consequences (testable):**
- Nomad uses the same goal and rules as Explorer, with less start money and/or fewer days (values in addendum).
- The journey summary shows which mode was played.

### 4.13 Two More Destinations [EXT]

#### FR-19: Madrid and Cape Town

**Consequences (testable):**
- MVP extension adds Madrid and Cape Town as destinations with cost factors, routes, fact cards, sights, and question sequences, for 10 destinations, 20 sights, and 150 questions in total.

### 4.14 Save and Resume [EXT]

#### FR-20: Save automatically

**Consequences (testable):**
- The journey is saved in the browser after every completed action.
- Reopening the game offers "Continue journey" or "New journey" when a saved journey exists.
- A saved journey that cannot be read is discarded with a message; the game does not crash.

### 4.15 Sound Effects [EXT]

**Description:** A small set of short sound effects can make the rewards more tangible. Sound is optional, off by default, and never the only signal, because the player often plays muted on a bus.

#### FR-24: Optional sound effects

The player can turn sound effects on or off from the menu.

**Consequences (testable):**
- Sound is off by default; the setting is stored in the browser (NFR-9).
- When sound is on, a short effect plays for: a stamp landing, departure on travel, a correct and a wrong trivia answer, and a completed city day. There is no music.
- No sound plays before the player's first tap (browser autoplay rules).
- Every event with a sound is also shown on screen; turning sound off removes no information.
- Every sound file is made by the team, AI-generated, or freely licensed, with source and license recorded (NFR-8).

### 4.16 Rank Title [EXT]

**Description:** A journey that reaches the goal is crowned with a rank title by its number of stamps. Five stamps reach the goal; more need work (SM-3), so the title gives a visible reason to trade days for money. It is a label only and changes no rule (§9.11, Decision U).

#### FR-25: Rank title on the journey summary

**Consequences (testable):**
- When the goal is reached (FR-11), the journey summary shows a rank title by the stamps counted: 5 → "Tourist", 6 → "Globetrotter", 7–8 → "Worldbound". The Worldbound threshold is content (`config.worldboundStamps`, 7; Decision U, #148).
- A journey that does not reach the goal shows no rank title, whatever its stamps (this includes call home, Decision N).
- The title is shown only on the journey summary, never during play, and as text, not by colour or icon alone (NFR-5).
- The title is computed by a rules query from the final state (NFR-2) and changes nothing in the journey.

## 5. Cross-Cutting NFRs

- **NFR-1 Determinism:** given the same content data and the same sequence of player actions, the game reaches exactly the same state. No randomness in the MVP.
- **NFR-2 Testability:** game rules are implemented separately from the user interface, so every FR consequence for the rules (FR-1, FR-4, FR-6 – FR-18, FR-21 – FR-23, FR-25) can be tested automatically without a browser.
- **NFR-3 Runs locally:** the game runs locally in a browser by following the README, with no accounts, API keys, paid services, or required backend. Any external service added later is optional: the game still runs without it, its keys live in `.env` (documented in `.env.example`, never committed), and automated tests use a mock instead of the live service.
- **NFR-4 Mobile first:** a full journey can be played on a 375 px-wide viewport without horizontal scrolling; it also works on tablet and PC.
- **NFR-5 Accessibility basics:** readable text on mobile, touch targets of at least 44 × 44 px, and information never conveyed by color alone. No formal WCAG certification.
- **NFR-6 Language:** all player-facing text, including fact cards, sights, and trivia, is in English, as are planning documents and code.
- **NFR-7 Content as data:** destinations, routes, prices, cost factors, fact cards, sights, and trivia are stored as data files separate from game code and can be changed without code changes. Graphics and sight photos live in their own assets folder. Test data (fixed game states and small test routes) lives with the automated tests, not in the game content files.
- **NFR-8 Content quality:** every fact card and trivia question is fact-checked by a team member and reviewed for stereotypes before it is merged; the reviewer is recorded in the Git history. Content (fact cards, sight facts, illustration photos, [EXT] trivia) goes through three steps: an AI content agent drafts it, a second AI agent fact-checks it and records what it flagged and corrected, and Christian Storum does the final check of facts, stereotypes and photo licences before merge. The other team member then reviews the content pull request independently on GitHub; that review is recorded separately in the PR (§9.6, Decision I). For trivia [EXT], the fact-check step uses two independent AI agents that check every question without seeing each other's verdicts. The final check is a review table per destination, with one row per question: question, correct answer, source link and both agents' verdicts. Christian Storum checks every row, and the table is committed with the content pull request. What the agents flag and what Christian corrects is kept as evidence of how the AI was supervised. Pictures for the quiz follow the same source and licence rule as photos (§9.11, Decision T). Photos come from freely licensed sources (e.g. Wikimedia Commons, Unsplash, Pexels) or are AI-generated; photos from ordinary web pages are never copied. Source, author and licence are recorded per photo, and licences that require attribution are credited in the game or README. Placeholder photos (typically AI-generated) are allowed in the MVP core and follow the same source and license rule; they can be replaced later without code changes (NFR-7, §9.5 Decision B).
- **NFR-9 No personal data:** the game collects and sends no personal data. Browser storage holds only game state, the intro flag, the optional traveller name (FR-1), and the sound setting (FR-24); none of it leaves the device. The separate playtest build (Story 4.6) also keeps a session record without the traveller name (identified only by P1–P5; the legs and the outcome) on the phone used for the session, and sends it only to the facilitator's laptop over the local network, never to the internet; it is not part of the delivered game.

## 6. Development Process Constraints

These serve the research goal and apply to how the product is built.

- Major features are developed through the BMAD chain (PRD → architecture → epics and stories) and implemented with Claude Code.
- Prompts and AI sessions for major features are stored in the repository.
- Every change reaches `main` through a pull request reviewed by the other team member.
- AI-generated code is not merged without passing automated tests and human review.
- The team can explain how AI was used, what it produced, what went wrong, how output was evaluated, and what humans changed or approved.
- Both team members can speak to testing, QA, and evaluation of AI-generated work — not only their own feature area.

## 7. Aesthetic and Tone

- **Visual direction:** world map, compass, travel routes, transport icons, passport and stamps; a sense of adventure with a clean, modern feel. The stamp and the photo album are the visual rewards. A logo and visual identity carry across the game, presentations, and documentation. Details belong to `bmad-ux`, which starts with sketches of the two key mobile screens: the map (choose destination and route) and the city day (accommodation, sights, travel on).
- **Voice:** short, warm, slightly playful English. Consequences are stated plainly before the player commits ("This costs 7 days and one stamp").
- **Anti-references:** no casino-style rewards, no pressure mechanics (timers, streak punishments), no stereotyped depictions of places or people.

## 8. Non-Goals (Explicit)

- Not a real travel planner: prices, routes, and times are game values, not real data.
- No multiplayer, leaderboards, or social features.
- No accounts, cloud saves, or backend in the MVP.
- No real-money payments, ads, or in-app purchases.
- No native mobile app.
- No randomness in the MVP (random events are post-MVP).
- No languages other than English in v1.
- No sound in the MVP core and no music; optional sound effects come last in the MVP extension (FR-24).

## 9. MVP Scope

The MVP is MVP core + MVP extension. The core is built and stabilized first; the extension is added on top.

### 9.1 MVP Core

FR-1 – FR-14, FR-21 – FR-22: start a journey with intro, map with home + 8 destinations and fact cards, travel by plane/train/bus, city days with cost factors, sights and photo album, money never below €0, stamps and goal, call home, journey end and summary — Explorer mode only. Plus NFR-1 – NFR-9.

### 9.2 MVP Extension

Built only after the core passes its tests and a playtest, one item at a time; each item is finished and tested before the next starts. The playtest of 2026-12-02 passed SM-2 and failed SM-2b; how the extension proceeds after that is set out under SM-C1 and in Decision S.

**Planned for the final week, in this order (§9.11, Decision S):**
1. Save and resume — FR-20 (Story 6.1), part of the `v1.0-core` edition.
2. Work, batch 1 — FR-15, FR-16, FR-25, in Copenhagen, Paris, Tokyo and London only (Decision O), shipped in that order. A conditional goal: built only behind `v1.0-core`, and merged only if green and reviewed by Saturday 12 December.

**Buffer (confirmed by Thomas Rothe on 2026-12-10, #140):** optional and not promised. Buffer work may start now, but it is merged only after batch 1 (#146, #168, #161) is merged, and only by Saturday 12 December (the last merge). In priority order: (a) **the map** (#160): land shapes and a Europe inset, which also solves the label overlap in #122; (b) **pictures for Work batch 2**; (c) **the rest of Work batch 2**: questions for Rome, Istanbul, New York and Sydney, built with the same kit as batch 1. Cuts go in reverse order: (c) first, the map last. The sound effects and the postcard were in the buffer until 2026-12-10 and moved to "Won't this time". **Cut rule (Thomas Rothe, 2026-12-07, review of #147, unchanged on 2026-12-10):** the buffer can never delay the core, Work batch 1, testing, documentation, the release or the submission on 15 December. It is cut automatically if the core, autosave (6.1), Work batch 1 or the required documentation is not finished.

**Won't this time:** Nomad mode (FR-18), accommodation tiers (FR-17, so every shift has 5 questions), night departures (FR-23), Madrid and Cape Town (FR-19), city-map headers, hostel cards, city music, sound effects (FR-24), the postcard. These are deliberate cuts, not forgotten work.

### 9.3 Decision: Time in the Core

In the MVP core, time is deliberately roomy: winning journeys use 14–16 of 30 days, and money is the binding constraint (addendum §6). Time only binds at about 14 days, which would give up the 30-day journey. The MVP extension makes time scarce: work turns spare days into money, so every day spent travelling or sightseeing is a day not earned. **Given up:** a core where time already hurts. **Revisit:** after the first playtest, measured by SM-2b. If SM-2b fails, the balance test (SM-3) is run with 21 days; 21 days is adopted if SM-3 still holds with 21 days, otherwise 30 days stay and slower routes are tried instead (§9.6, Decision J). **Outcome (2026-12-06):** SM-2b failed and SM-3 holds with 21 days, but 30 days are kept as a documented deviation from this lever (§9.11, Decision R).

### 9.4 Out of Scope for MVP

- Random events, skills and progression, trade and souvenirs, dynamic pricing, more transport consequences, more destinations, in-game AI travel assistant — post-MVP; pick one at a time. If the AI travel assistant is added, it is optional and follows NFR-3: the game runs without an API key, and tests use a mock.
- Items from the source document: inventory comes with trade and items (post-MVP); the travel journal is covered by stamps and the photo album; a player profile is not needed without accounts (§8) — the optional traveller name (FR-1) is a display label, not a profile; progression comes with skills (post-MVP).
- `[NOTE FOR PM]` Skills are the most requested post-MVP item in the team notes; revisit first if the MVP finishes early.

### 9.5 Decisions Before Development (2026-10-13)

- **A. Bergen is start and end point only.** Home has a direct plane route to every destination (addendum §4); allowing stopovers would make it a hub that bypasses Europe's plane/train/bus choices and would need a separate "end journey" rule. Travelling home always ends the journey (FR-7).
- **B. All 16 sights stay in the MVP core, with placeholder photos.** UJ-1, FR-21/22, SM-3, and the sight questions in FR-16 depend on them. The cost lies in photos and licensing, not facts, so the first version uses placeholder photos under NFR-8, swapped later via the assets folder.
- **C. Work has a fixed time cost; accommodation affects pay, not time.** A shift always costs 1 day. The accommodation tier sets shift length and thus pay (FR-15, FR-17). Work requires a city day at the destination in the current journey (confirmed rule, formerly an assumption).
- **D. Optional traveller name (added during UX, 2026-10-13).** The start screen offers an optional name field. The name is shown on the passport cover and in the journey summary, is stored only in the browser, and is never sent anywhere (NFR-9). It is a display label, not an account or profile (§8). Max 14 characters so it always fits the passport cover.
- **E. Rule clarifications from UX (2026-10-13).** Accommodation prices round halves up. A night departure's first night replaces the stay, so it adds its days minus 1 after the city day (FR-23). A shift after a city day that ended with a night departure counts as budget tier (FR-15).

### 9.6 Decisions After Instructor Feedback (2026-11-13)

Proposed on 2026-11-13 in response to `tilbakemelding-prd.md` (2026-11-12). The AI agent proposed the wording and Christian Storum chose each option; Thomas Rothe confirmed F–K, with a clarification of I, in his review of PR #4 (2026-11-15; approved 2026-11-16).

- **F. City day order.** A city day is applied as accommodation + day + stamp → 0–2 sights → day over (FR-8). Adopted from the instructor's suggestion §4.4.
- **G. Revisiting a sight.** A visited sight cannot be bought again; it can be reopened for free to view its photo and fact, with no reward (FR-22). Close to the instructor's suggestion ("not offered again"), plus free viewing. The team first chose "offered again at full price" and changed this the same day to free viewing, because a paid visit with no effect gives the player nothing. Replaces the former FR-22 assumption. EXPERIENCE.md updated.
- **H. Stranded vs out of days.** The team accepted the UX solution (EXPERIENCE.md → Can't-continue sheet): FR-12 and FR-13 now name the two ways a journey ends away from home. Closes UX Open Item 1.
- **I. Content ownership.** Three steps per item: an AI content agent drafts fact cards, sight facts, illustration photos and (EXT) trivia; a second AI agent fact-checks and logs its corrections; Christian Storum does the final check, including photo licences, before merge (NFR-8). The final check (Christian) and the independent review (the other team member, on the pull request) are two separate steps and are recorded separately. Closes the content half of Open Question 3.
- **J. Time measured in the playtest.** SM-2b is added with a lever decided in advance (§9.3). Adopted from the instructor's suggestion §4.1.
- **K. FR-4 is rule logic.** FR-4 joins NFR-2 and SM-1 (instructor §4.5).

### 9.7 Decisions After Competitive Research (2026-11-16)

- **L. Saving stays in the extension.** The group decided to keep FR-20 (save and resume) in [EXT], in its planned place in §9.2, because saving can be added in the extension without changing the core: the architecture already plans the saved journey for [EXT] (AD-8). The core therefore does not save a journey, and §1 promises one sitting. **Rejected:** the AI agent's recommendation to move a minimal autosave into the core (competitive research, recommendation 1; brainstorming 2026-11-16). **Given up:** a journey that survives a closed tab or a reload in the core. **Revisit:** if the playtest shows that journeys do not fit in one sitting. **Revisited (2026-12-07):** Decision S (§9.11) moves FR-20 ahead of Work into `v1.0-core`, because the game goes online on GitHub Pages, where a phone that reloads a background tab would lose the journey (Story 6.1).

### 9.8 Decisions During Implementation (2026-11-23)

- **M. City day warns when home becomes unreachable.** A city day uses a day just like travel, so it can make home unreachable in time without the player noticing. The City day screen therefore shows the same kind of warning as the route sheet (FR-4), and the city day is never blocked (FR-8). The rules query is added in Story 2.4, next to "Money's tight", and reuses the FR-4 rule. Decided by Christian Storum (issue #39), found in the elicitation of the Story 2.1 spec. **Rejected:** adding the flag in Story 2.1 (it would reopen an approved spec) and keeping FR-4's scope (the player would only see the warning after the day was spent). **Update 2026-11-25 (#68):** the rules query was added ahead of Story 2.4, as `cityDayStatus().homeUnreachable`; Story 2.4 only shows it.
- **N. Call home never reaches the goal (2026-11-25).** With call home counting towards the goal, a player could reach 6 stamps away from home, call home for free, keep Tokyo and win without work, which contradicts addendum §6 and §4.7 ("never better than buying a ticket"). A journey that ends by call home is now always "Goal not reached", whatever the stamps left. This supersedes the brief's "A player with 6 or more stamps can still reach the goal this way" and spec-3-1's literal reading of FR-11. Proposed by Thomas Rothe in the PR #70 review comments and agreed by Christian Storum (issue #66). **Rejected:** a two-stamp penalty (chosen first by CSE, then replaced: it depends on today's prices and days, and work can reopen the loophole), call home at €100 (it only works at today's prices), and 21 days (that is the §9.3 lever and depends on SM-2b).

### 9.9 Decisions Before the Work Epic (2026-11-30)

- **O. Work only where the question sequence is ready.** Work is offered only at a destination whose full 15-question sequence is merged and reviewed (FR-15, FR-16). Instructor suggestion (`tilbakemelding-prd.md` §4.3, Open Question 6). Eight destinations × 15 questions is 120 questions, and each one goes through the three NFR-8 steps; S4 is one week (`sprint-plan.md`). With this rule work can ship one destination at a time, and tests can use small sequences (NFR-7). Proposed by Christian Storum with Claude Code (issue #6), approved by Thomas Rothe in the review of #130 (2026-11-30). **Rejected:** all eight destinations at once (does not fit S4) and partial sequences (a destination with fewer than 15 questions would change shift counts per tier, FR-15 and addendum §5).
- **P. A shift prevents "stranded", strict reading.** Confirms the FR-13 [EXT] assumption. The journey is not stranded while a shift is available at the current destination (FR-15: a city day here, enough questions left, days remaining above 0). A city day that would first unlock a shift does not count: a player who arrives without money for any travel or a city day here, and cannot fit call home, is stranded as in the core. "Out of days" also requires that no shift is available, otherwise the journey could end while the player can still work. Every shift uses a day and questions, so the journey still always ends (§4.8). Proposed by Christian Storum with Claude Code (issue #8), approved by Thomas Rothe in the review of #130 (2026-11-30). **Rejected:** the wider reading (an affordable city day that would unlock a shift also prevents "stranded"): fairer to the player, but it makes the end rule depend on a two-step lookahead and is harder to test.

### 9.10 Decisions Before the Playtest (2026-11-30)

- **Q. A playtest build records the journey; the questions stay oral.** A separate build (`vite build --mode playtest`) lets the facilitator choose P1–P5, records each leg, the outcome and any reload on the phone, and shows an export for the report. SM-2 and SM-2b are still decided by the facilitator, and the questions are still asked aloud in the approved Norwegian wording. The build is optional: the approved paper protocol is what counts for Story 4.4, the observation sheet is filled in as approved, and the record is support and a check. The players use their own phones where possible, with the facilitator's phone as the alternative, and the phone used is noted per player. The game runs in a new private tab, and the record is sent only to the facilitator's laptop over the local network (through the preview server), never to the internet. The record is a test instrument (SM-C1), and the delivered build contains none of it. As an optional part 2, approved by Thomas Rothe on 30 November (decision 8 in #135, on the condition that the paper protocol still counts and nothing new is required before the playtest), the same preview also serves the observation sheet as a page on the facilitator's laptop (localhost only), with the same fields and order as the paper sheet, which stays as the fallback. If the build is not merged and checked on a real phone by 2 December, the playtest runs on paper only; the build never delays the playtest. Proposed by Christian Storum with Claude Code (sprint change proposal 2026-11-30), approved by Thomas Rothe with five clarifications in the #135 review (2026-11-30). **Rejected:** question sheets in the app (they change the SM-2b instrument after it was confirmed, and non-finishers never reach them), a form service or hosted backend (the data would go to a third party over the internet, NFR-9), an unmoderated link (SM-2 cannot be observed), and a hosted link sent before the session (it needs hosting, and a player who opens it early has seen the game).

### 9.11 Decisions for the Final Week (2026-12-06)

Proposed by Christian Storum in the final-week plan (`.docs/brainstorming/brainstorm-final-week-epics-5-7-2026-12-06/final-week-plan-2026-12-06.md`, #140) and approved with changes by Thomas Rothe on 2026-12-06 (review of #140, comment on #142). Written into this PRD on 2026-12-07 through #142 (`sprint-change-proposal-2026-12-07.md`).

- **R. 30 days are kept: a documented deviation from Decision J.** The playtest ran with 30 days on `dd880d3` (tag `playtest-v2`, 2026-12-02). SM-2b failed: 1 of 5 answered yes, and the three players who travelled furthest used 16, 16 and 17 of 30 days. Under §9.3 the balance test was then run with 21 days, and SM-3 holds (4 of 4 pass), so Decision J says to adopt 21 days. The team keeps 30 days instead. 21 days was never played by anyone, and switching would mean rewriting the scripted journeys in the test suite days before the feature freeze, which puts the tested core at risk. Decision J's alternative, slower routes, was not tried. **SM-2b stays a failed metric and an open test finding, not a resolved one**, and the core does nothing to change it. Work (§9.2) may give the spare days a price, as §9.3 intends, but that is a hypothesis that has not been measured; this PRD does not claim that Work fixes SM-2b. **Rejected:** adopting 21 days (never played, and a risk to the core before the freeze).
- **S. The final week: a safe edition first, then Work (2026-12-06, revised 2026-12-07).** Every review stop ends in an edition that can be published: `v1.0-core` (the core plus autosave, tagged Thursday 10 December once the release requirements are met), then Work batch 1. If batch 1 is not green by its gate, `v1.0-core` is submitted. Save and resume (FR-20) moves ahead of Work, which revisits Decision L, for two reasons. First, the game is published online (GitHub Pages), where a phone that reloads a background tab loses the journey. Second, 6.1 is small and does not touch the rules, so it can be finished and tagged as the fallback edition before Work starts. Work is limited to four cities because each question goes through the NFR-8 steps, and 60 questions is what fits the week.
  **Tokyo instead of Rome (proposed by Christian Storum on 2026-12-07; confirmed by Thomas Rothe in the review of #147, 2026-12-07).** Thomas approved batch 1 as the four European cities. Christian proposes swapping Rome for Tokyo at the same size. Tokyo is left only by plane, and its cheapest way out is €300, so it is where players run out of money; Europe has buses and trains to fall back on. Under Decision P an available shift keeps such a journey from ending as "stranded", and addendum §6 says Tokyo and Sydney need work. With Tokyo, UJ-3 can also be played. Tokyo content gets extra care in the stereotype check (NFR-8). Rome moves to buffer item (a).
  **Buffer (revised 2026-12-07):** the plan let buffer work start only when everything else was done by Friday 11 December. Because content is data and does not touch code, buffer work may now start once Thomas confirms it at the Thursday stop, but it is merged only after batch 1 and only by Saturday 12 December, so it cannot put `v1.0-core` or batch 1 at risk. Thomas Rothe confirmed this change in the review of #147 (2026-12-07); the buffer itself still needs his confirmation at the Thursday stop. **Cut rule (Thomas Rothe, 2026-12-07, review of #147):** the buffer is optional and not promised. It is cut automatically if the core, autosave (6.1), Work batch 1 or the required documentation is not finished. This also applies to the sounds and the postcard.
  The README's local run stays the official way to run the game (NFR-3), and the online edition is a static build with no server and no keys (NFR-9). Thomas's changes when approving: batch 2 out of scope, and Epics 6–7 do not start except 6.1. **Rejected:** all eight cities at once (does not fit the week), Tokyo as a fifth city in batch 1 (25 % more content), Nomad mode before Work (Work is the extension's planned answer to time, §9.3), and building Work without a tagged fallback.
- **T. Two fact-check agents and a review table for trivia.** 60 questions in one week is too many for a careful free-form check, and one AI agent can be wrong in the same way as the agent that drafted the question. Two independent agents catch more, and a fixed table lets Christian check every row quickly while the reviewer sees the same evidence. All three NFR-8 steps are kept, and so is the independent PR review (final-week plan, decision 7). **Rejected:** Christian spot-checking a sample of the questions (Claude advised against it in the brainstorm because it weakens NFR-8, and Christian changed course).
- **U. Rank titles reward more than five stamps (FR-25).** The goal stays "at least 5"; a title shows how far beyond it the player went. Titles are shown only for a reached goal, so a failed journey with many stamps does not get a title next to "Goal not reached". The names avoid "Explorer" (the mode and the passport cover), "Traveller" (the default traveller name) and the names of other games (§1.1). Final-week plan, decision 5; the names were changed from Explorer / Globetrotter / True Nomad by Christian on 2026-12-07 because of the clash with Explorer mode and Nomad mode. Whether 8 stamps can be reached with work in four cities is checked in the balance test with Work. **Outcome (2026-12-12, #148):** with Work in all eight cities on the real questions and every answer right (€24 each), the exhaustive balance search finds goal sets with 5, 6 and 7 stamps, also with a full album, but never 8; the cheapest 8-stamp journey is €45 short. Worldbound is therefore given at 7–8 stamps (`config.worldboundStamps`), 6 is Globetrotter; the economy, prices and rules are unchanged (proposed by Christian Storum after elicitation, approved by Thomas Rothe on #148, 2026-12-12). **Deviation:** the plan (#148, sprint plan Risks) said to keep the title and record the finding; the finding is kept and only the label moves. **Rejected:** raising the pay to €25 (leaves one 8-stamp route with €15 to spare, no room for a wrong answer, and changes the tested economy days before the freeze), capping the journey at 7 stamps (the same result as moving the label, with more code). **Rejected (earlier):** a title for every journey (it would reward a failed journey) and a hint during play (it would add pressure, §7).

## 10. Success Metrics

**Primary**
- **SM-1 Rules are verified:** every testable consequence of FR-1, FR-4, FR-6 – FR-14, and FR-21 – FR-22 has at least one automated test, and all pass. Validates FR-1, FR-4, FR-6 – FR-14, FR-21, FR-22.
- **SM-2 A first-time player can finish:** at least 4 of 5 first-time playtesters complete a journey on a phone without help from the team. Validates FR-2 – FR-14, NFR-4.
- **SM-2b Players feel the clock:** after the playtest, each of the 5 playtesters is asked: "Did you at least once choose a faster and pricier (or slower and cheaper) transport mode because of the days?" At least 3 of 5 answer yes. If not, the lever in §9.3 applies. Validates §1 (time against money), §9.3.
- **SM-3 The goal is reachable with real choices:** in Explorer mode without work or sights, at least 3 different sets of 5 destinations can reach the goal; with a full photo album, at least 1 set can; and no journey that reaches 6 stamps fits within €1,500 (verified by a balance test over the content data). Validates FR-6, FR-8, FR-11, FR-21.

**Secondary**
- **SM-4 Runs for others:** a person outside the team can run the game locally from the README in under 10 minutes. Validates NFR-3.
- **SM-5 Traceable process:** every major feature has a pull request with linked prompts/AI session, test results, and a human review. Validates §6.

**Counter-metrics (do not optimize)**
- **SM-C1 Feature count:** do not add extension or post-MVP features to raise the feature count while core tests or the playtest fail. Counterbalances SM-1, SM-2.
  *Applied 2026-12-06 (Decision S):* the core tests pass and SM-2 passed (5 of 5), but SM-2b failed (1 of 5). Work is still built, for three reasons. It is not added to raise the feature count: §9.3 names work as the extension's planned way to make time matter. It is built only after the core is tagged as `v1.0-core`, so the core that passed the playtest is not changed by it. And it can be dropped without loss if it is not green by its gate. Whether Work changes SM-2b is not measured (Decision R).
- **SM-C2 Ease:** do not lower prices until every player wins; a journey that ignores costs should fail. Counterbalances SM-2, SM-3.
- **SM-C3 Test count:** the number of tests is not a goal; coverage of rule consequences is. Counterbalances SM-1.

## 11. Open Questions

1. **Tokyo and Sydney in the core.** With the proposed prices, no winning core journey includes Tokyo or Sydney; they become reachable once work exists. Keep this as a deliberate "far destinations need work" design, or lower long-haul prices?
2. **Nomad values and night departures.** Proposed Nomad: €1,000 and 30 days. Night departures make the game easier (6 stamps become reachable without work); prices for both are checked with the balance test once work exists. Since Decision E, a night departure saves both the stay and a day, which makes it stronger still.
3. ~~Team split~~ — resolved 2026-11-16: content ownership is settled (Decision I); the implementation split and review pairs were agreed in Thomas Rothe's review of PR #4, with UI work starting in Sprint 1 and both team members testing and reviewing the rules logic. See the sprint plan (`.docs/implementation-artifacts/sprint-plan.md`).
4. **AI travel assistant.** Reserve architectural room for it now, or treat it as fully deferred? Currently fully deferred.
5. ~~UJ-3 balance~~ — resolved 2026-11-13: UJ-3 now uses two shifts (§2.4).
6. ~~Work offered per destination [EXT]~~ — resolved 2026-11-30: the instructor's suggestion is adopted (§9.9, Decision O; issue #6).
7. **Night-departure direction [EXT].** Routes are bidirectional; addendum §5 lists one direction per night departure. UX assumes night departures exist only in the listed direction. Deferred 2026-11-30 (issue #7): the night departures item (Epic 7) is not expected before the deadline. Until it is decided, the listed direction applies, as UX assumes. Decide if the Night departures item starts.

## 12. Assumptions Index

- §2.4 — UJ-1, UJ-2, UJ-3 are illustrative journeys written from the brief.
- FR-2 — "first visit" is detected via browser storage; without storage, the intro shows every time.
- FR-12 — call home removes the most recently earned stamp.
- ~~FR-22 — an already visited sight is not offered again~~ — replaced by Decision G (2026-11-13).
- ~~FR-13 — [EXT] a possible shift prevents "stranded" once work exists~~ — confirmed with a strict reading, 2026-11-30 (§9.9, Decision P; issue #8).
- §9.2 — until accommodation tiers exist, every shift has 5 questions.
- FR-15 — partial shifts are not offered when too few questions remain.
- Addendum — all prices, days, cost factors, the base accommodation price, sight names and ticket prices, night departure routes, tier multipliers, and Nomad values are proposals to be confirmed by the balance test and playtests.

## 13. Revision Log

- **2026-11-13 — revision after instructor feedback** (`tilbakemelding-prd.md`, 2026-11-12). Changed: UJ-3 recomputed (two shifts, €456 → Sydney with €156); FR-8 city day order (Decision F); FR-22 revisit rule (Decision G); FR-12/FR-13 stranded vs out of days (Decision H); NFR-8 content ownership (Decision I); SM-2b and the §9.3 lever (Decision J); FR-4 added to NFR-2 and SM-1 (Decision K); Open Questions 3, 5 updated, 6 and 7 added. Not changed: all addendum values. FR numbers are stable and not in numeric order in §4 (FR-21/22 sit in §4.5, FR-23/24 in §4.11 and §4.15); FR index below.
- **2026-11-16 — corrections after Thomas Rothe's review of PR #4.** Changed: references to Decisions F, H and J now point to §9.6 (were §9.5); NFR-8 duplicate photo sentence removed and the independent PR review added as a separate step; Decision I clarified the same way; §9.6 intro states who chose and who confirmed F–K; Open Question 3 resolved. Not changed: all rules and addendum values.
- **2026-11-16 — §1.1 Inspiration, Not a Copy added** (issue #14), based on the competitive research of the same day. Names the Backpacker series, what NOMAD shares with it and what is its own; the name is kept to planning documents (team choice). Not changed: rules and values.
- **2026-11-16 — saving stays in the extension** (issue #13, Decision L). Decided by the group. Changed: §1 "one or two sittings" → "one sitting"; §9.7 added with Decision L. Not changed: FR-20 and its place in §9.2, the architecture and the epics (they already keep saving in [EXT]), rules and values.
- **2026-11-17 — follow-up to Thomas Rothe's approval of PR #4.** Changed: §9.6 intro dates his review to 2026-11-15 (approved 2026-11-16). Not changed: all rules and addendum values.
- **2026-11-23 — city-day home-unreachable warning** (issue #39, Decision M). Changed: FR-8 gains a warning consequence; §9.8 added. Not changed: FR-4, addendum values, the Story 2.1 spec.
- **2026-11-25 — call home never reaches the goal** (issue #66, Decision N). Changed: FR-11 (goal only when arriving home by travel); FR-12 (the offer states that the goal will not be reached); the comparison table in §1.1; §9.8 gains Decision N; addendum §6 gains a note. The summary copy for a called-home journey lives in EXPERIENCE.md (`sum.notReached`) and the Story 3.3 AC; FR-14's list of what the summary shows is unchanged. Not changed: FR-12 (7 days, one stamp, €0), addendum values. Sprint change proposal: `sprint-change-proposal-2026-11-25.md`.
- **2026-11-30 — decisions before the Work epic** (issues #6, #7, #8). Changed: FR-13 (a shift prevents "stranded", strict reading; "out of days" also requires no available shift); FR-15 (work only where the question sequence is ready); FR-16 (15 questions per destination with work); §9.9 added with Decisions O and P; §11 Open Question 6 resolved, Open Question 7 deferred; §12 FR-13 assumption confirmed. Not changed: addendum values, the core rules (FR-13 core behaviour is the same), EXPERIENCE.md (the "no work here" string belongs to Story 5.3). Decision note: `.docs/implementation-artifacts/decision-proposal-epic-5.md`.
- **2026-11-30 — playtest build** (Decision Q). Changed: NFR-9 gains one sentence for the playtest build (the record goes only to the facilitator's laptop, and it is identified by P1–P5 rather than called anonymous); §9.10 added with Decision Q. Not changed: SM-2, SM-2b, all FRs, the rules and the content. Sprint change proposal: `sprint-change-proposal-2026-11-30.md`.
- **2026-12-07 — the final week** (issue #142, from the final-week plan approved with changes by Thomas Rothe in #140). Changed: §9.3 gains its outcome; §9.11 added with Decisions R (30 days kept, a documented deviation from Decision J; SM-2b stays failed), S (`v1.0-core` with autosave first, then Work batch 1 in Copenhagen, Paris, Tokyo and London, online through GitHub Pages; Tokyo instead of Rome and the earlier buffer start confirmed by Thomas in the review of #147, with his cut rule for the buffer), T (two fact-check agents and a review table for trivia) and U (rank titles); §9.2 reordered, with a buffer that needs a new confirmation and a "Won't this time" list (FR-17, FR-18, FR-19, FR-23); SM-C1 gains a note on how it was applied, and §9.2's intro refers to it; NFR-8 gains the trivia check; NFR-2 adds FR-25; §4.16 and FR-25 added; the glossary gains "Rank title"; UJ-3 gains a delivered-scope note. Not changed: the core rules, FR-1 – FR-24, all addendum values (30 days remain), SM-1 – SM-3, Decision L's text (S revisits it). The rank-title strings and the Work screens in EXPERIENCE.md belong to Story 5.3. Sprint change proposal: `sprint-change-proposal-2026-12-07.md`.
- **2026-12-10 — buffer confirmed** (Thomas Rothe's final decision on #140, review stop 2). Changed: §9.2's buffer is confirmed as optional and reordered: the map (#160) first, then the pictures for Work batch 2, then the rest of Work batch 2; cuts go in reverse order. The sound effects (FR-24) and the postcard move to "Won't this time". Also decided at the same stop: GO for `v1.0-core` (tagged on `6f904c9`), and the quiz reuses the sights' drawings for the two sight questions per city (D3 in the Story 5.2 spec), so batch 1 needs 12 new drawings instead of 20. Not changed: the cut rule from #147, the deadlines (last merge 12 December, everything locked 13 December at 17:00, submission 15 December), the core rules, FR-1 – FR-25, all addendum values.

- **2026-12-12 — rank threshold after the balance test with Work** (#148). Changed: FR-25 thresholds (6 → Globetrotter, 7–8 → Worldbound, from `config.worldboundStamps`); §9.11 Decision U gains its outcome and the deviation from the plan. Not changed: the goal (5 stamps), the economy, prices and rules.

**FR index:** FR-1 §4.1 · FR-2 §4.1 · FR-3 §4.2 · FR-4 §4.2 · FR-5 §4.2 · FR-6 §4.3 · FR-7 §4.3 · FR-8 §4.4 · FR-9 §4.4 · FR-10 §4.6 · FR-11 §4.6 · FR-12 §4.7 · FR-13 §4.8 · FR-14 §4.8 · FR-15 §4.9 · FR-16 §4.9 · FR-17 §4.10 · FR-18 §4.12 · FR-19 §4.13 · FR-20 §4.14 · FR-21 §4.5 · FR-22 §4.5 · FR-23 §4.11 · FR-24 §4.15 · FR-25 §4.16
