# FR → test map (SM-1)

Story 4.1. One row per testable consequence in PRD §4
(`.docs/planning-artifacts/prds/prd-worldbound-nomad-2026-10-12/prd.md`) for the
SM-1 requirements FR-1, FR-4, FR-6 – FR-14, FR-21 and FR-22. A consequence with
both a rules part and a UI part has one row per part. Story 4.4's test report
links here.

`tests/traceability.test.ts` keeps this map honest: it fails when an SM-1 FR
has no row, or when a named test file does not exist or no longer contains
every title in the row's `describe › it` path. Titles are written exactly as
in the source, so an `it.each` row shows its template (`$name`, `%s`). Story
3.3 replaced the last `pending Story 3.3` rows (FR-14) with tests and removed
the guard's exception for that marker, so every row must now name a test.
The number of rows per FR is pinned in `EXPECTED_ROWS` in the guard, so a
deleted row fails by name; change the count together with the map.

The SM-3 balance test (`tests/balance/balance.test.ts`) excludes call home: a
journey counts only when it travels home (PRD addendum §6 model). That model
is complete, because a journey ended by call home never reaches the goal (PRD
Decision N, #66).

Consequences that cannot be tested yet are listed under
[Flagged](#flagged-consequences-with-no-test-yet) below the table, outside it,
with the story that owns them.

| FR | Consequence | Test file | Test (`describe › it`) |
| --- | --- | --- | --- |
| FR-1 | A new Explorer journey starts at home with 0 days used, 0 stamps and an empty album | `tests/rules/startJourney.test.ts` | FR-1 start a journey › starts at home with the fixture's Explorer values |
| FR-1 | The real Explorer journey has €1,500 and 30 days | `tests/rules/startJourney.test.ts` | FR-1 start a journey › uses the real content: €1,500 and 30 days |
| FR-1 | Starting a new journey replaces the one in progress (rules part; the confirmation is [EXT]) | `tests/rules/startJourney.test.ts` | FR-1 start a journey › restarts from an existing state with a fresh state |
| FR-1 | The traveller name is optional and capped at 14 characters | `tests/rules/startJourney.test.ts` | FR-1 start a journey › traveller name › keeps the first 14 of 20 graphemes, including æøå |
| FR-1 | Without a name, "Traveller" is used | `tests/rules/startJourney.test.ts` | FR-1 start a journey › traveller name › uses Traveller for %j |
| FR-1 | The name never affects the rules | `tests/rules/startJourney.test.ts` | FR-1 start a journey › traveller name › never affects the rules: the same actions give the same journey |
| FR-1 | The name field caps input at 14 and shows the name on the passport preview | `tests/ui/NameField.test.tsx` | FR-1 name rule in the field › updates the counter and the passport preview as the player types |
| FR-1 | The traveller name is shown on the Passport cover (Story 2.5) | `tests/ui/Passport.test.tsx` | Story 2.5 AC3 / FR-1 passport cover › shows the mode, the traveller name, the count and the goal line |
| FR-1 | The name is shown in the journey summary, on its passport cover (UI part) | `tests/ui/JourneySummary.test.tsx` | FR-14 FR-1 traveller name › shows the name on the passport cover |
| FR-4 | Only routes in the route data are shown, with each mode's price and days | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › route query › lists Copenhagen's routes from the real content |
| FR-4 | A place with no route from here cannot be a travel target | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › rejected › $position → $to by $mode: NO_ROUTE |
| FR-4 | Unaffordable modes and modes longer than the days remaining are unavailable with the reason | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › rejected › $name: $reason in query and apply |
| FR-4 | The route query and `apply` agree on every option | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › query and apply agree (AD-3) › gives the same reason for every option, and accepts every available one |
| FR-4 | An option after which home is out of reach warns but is not blocked | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › home-unreachable warning › warns but stays available when home is out of reach after travel |
| FR-4 | The warning uses the shortest route home in days, ignoring money | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › home-unreachable warning › uses the fewest days per route, ignoring money |
| FR-4 | The Route sheet shows each mode's price and days (UI part) | `tests/ui/RouteSheet.test.tsx` | Story 1.6 AC2 / FR-4 route sheet › shows every mode's price and days from routesFrom (Bergen → Copenhagen) |
| FR-4 | The Route sheet shows an unavailable mode with its reason (UI part) | `tests/ui/RouteSheet.test.tsx` | Story 1.6 AC2 / FR-4 route sheet › marks modes the player cannot afford with the reason (NOT_ENOUGH_MONEY) |
| FR-4 | The Route sheet shows the home warning as icon + text and keeps the row selectable (UI part) | `tests/ui/RouteSheet.test.tsx` | Story 1.6 AC2 / FR-4 route sheet › shows the home warning as icon + text on a selectable row |
| FR-6 | Travel deducts exactly the price, adds exactly the days and moves to the other end | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel › travels home to alpha by bus |
| FR-6 | Before travel, the money, days and stamps after the trip come from the rules (`travelPreview`, rules part) | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel preview (#71, AD-3) › shows money, days and stamps after a trip that goes on |
| FR-6 | Travel is rejected when the price exceeds money or the days exceed days remaining, state unchanged | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › rejected › $name: $reason in query and apply |
| FR-6 | Money equal to the price and days equal to the days remaining are allowed | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel › allows days equal to the days remaining |
| FR-6 | A whole journey of travel on the real content (UJ-1) | `tests/rules/journeys.test.ts` | FR-6 FR-8 FR-10 FR-11 FR-21 FR-22 UJ-1 Ingrid reaches the goal (real content) › ends home after 16 days with €423, 5 stamps, 2 photos and the goal reached |
| FR-7 | Arriving home ends the journey (rules part) | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › arriving home › ends the journey with goalNotReached and 0 stamps |
| FR-7 | No action except a new journey is possible after arriving home | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › arriving home › rejects further travel after arriving home |
| FR-7 | Before travel home, the rules say the goal will be reached when the stamps meet it (`travelPreview`, rules part) | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel preview (#71, AD-3) › shows goalReached for a trip home with enough stamps |
| FR-7 | Before travel home, the rules say the goal will not be reached one stamp short (`travelPreview`, rules part) | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel preview (#71, AD-3) › shows goalNotReached for a trip home one stamp short |
| FR-7 | The travel preview agrees with `apply` on every trip, including the outcome and fail reason (AD-3) | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel preview (#71, AD-3) › agrees with apply on every trip, including every outcome and fail reason |
| FR-7 | Before travel home, the game shows the stamp count and asks for confirmation; "Not now" changes nothing (UI part) | `tests/ui/Travel.test.tsx` | Story 1.7 AC2 / FR-7 travel home › Not now returns to the route sheet and nothing changes |
| FR-7 | Before travel home, the game shows whether the goal will be reached, from `travelPreview()` (UI part) | `tests/ui/RouteSheet.test.tsx` | Story 1.7 / FR-6 FR-7 travelPreview in the route sheet › says the goal will be reached when travelPreview says so |
| FR-7 | Arriving home shows the journey summary (UI part) | `tests/ui/JourneySummary.test.tsx` | FR-7 FR-13 FR-14 summary in the app › arriving home shows the journey summary |
| FR-8 | A city day deducts base × cost factor, rounded halves up | `tests/rules/money.test.ts` | FR-8 AD-5 accommodationPrice › accommodationPrice(%d, %s) is %d |
| FR-8 | The real stays match PRD addendum §2 | `tests/rules/money.test.ts` | FR-8 AD-5 accommodationPrice › gives the stays of PRD addendum §2 for the real content |
| FR-8 | A city day deducts the stay and adds 1 day | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › stay and stamp › spends a city day in Paris with the real content |
| FR-8 | A city day is unavailable when money is below the stay or 0 days remain; not possible at home | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › rejected › $name: $reason |
| FR-8 | Money equal to the stay is allowed | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › stay and stamp › allows money equal to the stay |
| FR-8 | Fixed order: the stay first, then the sights from the money left | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › sights › rejects a sight the money left cannot pay |
| FR-8 | A draft charges nothing until the day is confirmed; the plan says what `apply` would decide | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › query and apply agree (AD-3) › agrees in every cell of the grid over %s |
| FR-8 | A city-day plan gives the day after the city day from `apply`, also on the last day (#92) | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › queries › gives the day after the city day, with or without sights |
| FR-8 | A rejected city-day plan keeps today's day (#92) | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › queries › keeps today's day when the plan is rejected: %s |
| FR-8 | A city day that makes home unreachable in time warns, and is never blocked (Decision M, rules part) | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › home-unreachable warning › warns but does not block when home is out of reach after the day |
| FR-8 | The City day screen lets the player pick sights before "End the day"; the total comes from `cityDayPlan()` and nothing is charged before (UI part) | `tests/ui/CityDay.test.tsx` | Story 2.4 AC1 / FR-8 FR-21 sights and the running total › updates the total from cityDayPlan as up to 2 sights are toggled |
| FR-8 | The City day screen shows the home-unreachable warning from `cityDayStatus().homeUnreachable` and "End the day" stays available (UI part) | `tests/ui/CityDay.test.tsx` | Story 2.4 AC2 / FR-8 home-unreachable warning (Decision M) › warns from cityDayStatus and keeps End the day available |
| FR-9 | No action takes money below €0: money equal to the cost reaches exactly €0 | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel › allows money equal to the price |
| FR-9 | No action takes money below €0: a stay and both sights equal to the money | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › sights › allows money equal to the stay and both sights |
| FR-9 | Every action whose cost exceeds money is unavailable with the reason (travel) | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › query and apply agree (AD-3) › gives the same reason for every option, and accepts every available one |
| FR-9 | Every action whose cost exceeds money is unavailable with the reason (city day and sights) | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › query and apply agree (AD-3) › agrees in every cell of the grid over %s |
| FR-9 | Every action whose cost exceeds money is unavailable with the reason (call home) | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › query and apply agree (AD-3) › gives the same availability and reason as apply in every case |
| FR-9 | Travel the player cannot afford is shown as unavailable with the reason (Route sheet, UI part) | `tests/ui/RouteSheet.test.tsx` | Story 1.6 AC2 / FR-4 route sheet › marks modes the player cannot afford with the reason (NOT_ENOUGH_MONEY) |
| FR-9 | A call home that is not available is shown as unavailable with the reason and cannot be confirmed (Call home sheet, UI part) | `tests/ui/CallHome.test.tsx` | FR-12 call home sheet content › an unavailable call home cannot be confirmed and says why |
| FR-10 | The first city day at a destination adds one stamp | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › stay and stamp › spends a city day in Paris with the real content |
| FR-10 | Later city days at the same destination add no stamp | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › stay and stamp › gives no new stamp on a repeat city day |
| FR-10 | Later visits add no stamp (UJ-2: three New York city days, one stamp) | `tests/rules/end.test.ts` | FR-11 FR-12 FR-13 UJ-2 Jonas calls home from Rome (real content) › calls home at 10 days: 17 days, 3 stamps, €20, goal not reached |
| FR-10 | Home never gives a stamp | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › rejected › $name: $reason |
| FR-10 | Arriving without a city day gives no stamp | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › travel › leaves stamps, album, cityDays and calledHome unchanged |
| FR-10 | Arriving without a city day gives no stamp (UJ-1, real content) | `tests/rules/journeys.test.ts` | FR-6 FR-8 FR-10 FR-11 FR-21 FR-22 UJ-1 Ingrid reaches the goal (real content) › arrives in Copenhagen with €1,430 on Day 3 and in Paris with €1,270 on Day 6 |
| FR-11 | Home with at least the goal's stamps within the days is goalReached | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › arriving home › ends the journey with goalReached when stamps meet the goal |
| FR-11 | Home one stamp short is goalNotReached | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › arriving home › ends the journey with goalNotReached one stamp short of the goal |
| FR-11 | Home with enough stamps but more days than the total is goalNotReached | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › evaluateEnd › home with enough stamps but more days than the total is goalNotReached |
| FR-11 | Home with 5 stamps in 16 days on the real content is goalReached (UJ-1) | `tests/rules/journeys.test.ts` | FR-6 FR-8 FR-10 FR-11 FR-21 FR-22 UJ-1 Ingrid reaches the goal (real content) › ends home after 16 days with €423, 5 stamps, 2 photos and the goal reached |
| FR-11 | Stamps removed by call home are not counted | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › goes home, uses the days, removes the last stamp and keeps the money |
| FR-11 | A journey ended by call home is goalNotReached, even with enough stamps left (Decision N) | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › does not reach the goal after call home, even with enough stamps left (Decision N) |
| FR-11 | The same home state with enough stamps in time is goalReached only when not called home (Decision N) | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › evaluateEnd › home with enough stamps in time is goalReached only when not called home (Decision N) |
| FR-11 | The #66 loophole on the real content: 6 stamps, call home from Sydney, Tokyo kept, goal not reached (Decision N) | `tests/rules/end.test.ts` | FR-11 FR-12 Decision N the #66 call-home loophole is closed (real content) › calls home from Sydney with 6 stamps and ends with Tokyo kept but the goal not reached |
| FR-12 | Call home is not offered when money equals the cheapest fare | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › rejects, with state unchanged, in the fixed order › CALL_HOME_NOT_OFFERED when money equals the cheapest fare |
| FR-12 | Call home is not offered at home or after the end | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › callHomeStatus › is not offered at home or after the end |
| FR-12 | Call home is offered at a destination with no routes | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › is offered at a destination with no routes, whatever the money |
| FR-12 | The offer shows its cost (7 days, one stamp) before the player confirms (rules part) | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › callHomeStatus › shows the cost before confirming |
| FR-12 | Call home adds the days, removes one stamp, costs no money and moves home | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › goes home, uses the days, removes the last stamp and keeps the money |
| FR-12 | Call home with no stamps removes none | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › keeps empty stamps empty with no stamps |
| FR-12 | 7 days, 1 stamp, €0 on the real content (UJ-2) | `tests/rules/end.test.ts` | FR-11 FR-12 FR-13 UJ-2 Jonas calls home from Rome (real content) › calls home at 10 days: 17 days, 3 stamps, €20, goal not reached |
| FR-12 | Call home that does not fit the days remaining is unavailable (stranded) | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › callHomeStatus › shows offered but not fitting (stranded) as unavailable |
| FR-12 | Call home that does not fit ends the journey stranded (UJ-2 at 24 days) | `tests/rules/end.test.ts` | FR-11 FR-12 FR-13 UJ-2 Jonas calls home from Rome (real content) › the same situation at 24 days used ends stranded with 4 stamps |
| FR-12 | While offered, call home stays available after a rejected action and a city day, until used (rules part) | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › stays offered after a rejected action and a city day until it is used |
| FR-12 | The end state marks the journey as called home (rules part of the summary mark) | `tests/rules/end.test.ts` | FR-11 FR-12 FR-13 UJ-2 Jonas calls home from Rome (real content) › calls home at 10 days: 17 days, 3 stamps, €20, goal not reached |
| FR-12 | The most recently earned stamp is removed | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › removes the last stampPenalty stamps, or fewer if there are fewer |
| FR-12 | The Call home sheet opens by itself once, after the arrival card closes, and shows the cost before the confirm (UI part; no-stamp copy) | `tests/ui/CallHome.test.tsx` | FR-12 call home sheet in the app › opens by itself once the arrival card closes, with the cost first (no stamps) |
| FR-12 | "Not now" closes the sheet, it does not reopen by itself during the stay, and the offer stays (UI part) | `tests/ui/CallHome.test.tsx` | FR-12 call home sheet in the app › Not now closes it, focus goes to the Map headline, and it does not reopen by itself |
| FR-12 | "Call home" on the city-day card reopens the sheet while the offer holds | `tests/ui/CallHome.test.tsx` | FR-12 call home sheet in the app › reopens from Call home on the city-day card, and focus returns to it |
| FR-12 | In the route sheet "Call home" replaces the primary and swaps to the Call home content (D1) | `tests/ui/CallHome.test.tsx` | FR-12 call home sheet in the app › in the route sheet, Call home replaces the primary and swaps the content; Not now swaps back (D1) |
| FR-12 | Confirming call home ends on the summary with "Called home" and "Goal not reached" (UI part) | `tests/ui/CallHome.test.tsx` | FR-12 call home sheet in the app › confirming shows the summary: Called home, Goal not reached |
| FR-12 | The sheet shows 7 days and one stamp, the day after, the stamp that goes and the slot that empties (UJ-2, UI part) | `tests/ui/CallHome.test.tsx` | FR-12 call home sheet content › UJ-2: shows 7 days and one stamp, Day 11 → 18, Stamps 4 → 3 (Rome removed), Slot 4 empties |
| FR-12 | The auto-open on Map mount pushes one history entry in StrictMode, and Back closes it | `tests/ui/CallHome.test.tsx` | FR-12 call home auto-open on Map mount › in StrictMode pushes one history entry on mount, and Back closes the sheet |
| FR-13 | The journey ends when the player arrives home by travel | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › arriving home › ends the journey with goalNotReached and 0 stamps |
| FR-13 | The journey ends when the player arrives home by call home | `tests/rules/callHome.test.ts` | FR-12 FR-11 call home › apply › goes home, uses the days, removes the last stamp and keeps the money |
| FR-13 | Stranded: call home offered but not fitting ends the journey | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › stranded › a city day that leaves call home offered but not fitting ends stranded |
| FR-13 | Stranded even if a city day is still affordable | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › stranded › ends stranded even if a city day is still affordable |
| FR-13 | Not stranded while call home is offered and fits | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › stranded › continues while call home is offered and fits |
| FR-13 | Out of days: no travel that fits, no city day, no call home | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › out of days › affordable routes but none fits and 0 days left ends outOfDays |
| FR-13 | Out of days when call home is offered and fits but cannot be paid | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › out of days › ends outOfDays when call home is offered and fits but cannot be paid |
| FR-13 | Not out of days while a city day is still possible | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › out of days › continues while a city day is still possible |
| FR-13 | Not out of days while an affordable route still fits | `tests/rules/end.test.ts` | FR-13 FR-11 end rules › out of days › continues while an affordable route still fits |
| FR-13 | A journey that ends away from home is failed with its reason (rules part; the copy is FR-14) | `tests/rules/end.test.ts` | FR-11 FR-12 FR-13 UJ-2 Jonas calls home from Rome (real content) › the same situation at 24 days used ends stranded with 4 stamps |
| FR-13 | After the end, no action is possible except a new journey | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › rejected › rejects everything but startJourney after the journey ended |
| FR-13 | A trip that ends the journey away from home opens the Can't-continue sheet, focus on its headline, with no arrival card (D4) | `tests/ui/CantContinue.test.tsx` | FR-13 can't-continue sheet, stranded › opens from the trip that ends the journey, with focus on its headline and no arrival card (D4) |
| FR-13 | Stranded: the sheet says calling home does not fit the days left, with the day bar (UI part, UJ-2 edge case) | `tests/ui/CantContinue.test.tsx` | FR-13 can't-continue sheet, stranded › says why, with the day bar: 6 days left, Day 11 is the last day, 1 day too many |
| FR-13 | The Can't-continue sheet cannot be dismissed; "See your journey" opens the summary | `tests/ui/CantContinue.test.tsx` | FR-13 can't-continue sheet, stranded › cannot be dismissed: no ×, Esc and the scrim do nothing; See your journey opens the summary |
| FR-13 | A new journey that fails too shows the Can't-continue sheet again before the summary | `tests/ui/CantContinue.test.tsx` | FR-13 can't-continue sheet, stranded › a new journey that fails too shows the sheet again before the summary |
| FR-13 | Out of days: the sheet names the city, shows no day bar, and opens the summary (UI part) | `tests/ui/CantContinue.test.tsx` | FR-13 can't-continue sheet, out of days › says You're out of days in Paris, with no day bar, then opens the summary |
| FR-13 | [EXT] Call home offered but not fitting does not end the journey while a shift is available here (Decision P) | `tests/rules/work.test.ts` | FR-13 Decision P a shift prevents stranded (strict reading) › a city day that leaves call home offered but not fitting continues while a shift is available |
| FR-13 | [EXT] A broke arrival without a city day here is stranded even where work exists (strict reading) | `tests/rules/work.test.ts` | FR-13 Decision P a shift prevents stranded (strict reading) › broke on arrival without a city day here is stranded, even where work exists |
| FR-13 | [EXT] With the questions used up, the stranded rule applies as in the core | `tests/rules/work.test.ts` | FR-13 Decision P a shift prevents stranded (strict reading) › the last questions used up, broke and call home not fitting, is stranded |
| FR-13 | [EXT] Out of days also needs no available shift (Decision P) | `tests/rules/work.test.ts` | FR-13 Decision P a shift prevents stranded (strict reading) › is not out of days while a shift is available |
| FR-13 | [EXT] Every shift uses a day and questions, so the journey still ends | `tests/rules/work.test.ts` | FR-13 Decision P a shift prevents stranded (strict reading) › the journey still ends: the answer that uses the last questions ends it stranded |
| FR-13 | [EXT] Broke on returning to a city with an earlier city day and questions left, the journey goes on | `tests/rules/work.test.ts` | FR-13 Decision P a shift prevents stranded (strict reading) › broke on returning to a city with an earlier city day and questions left, the journey goes on |
| FR-13 | [EXT] Call home fits and a shift is available: both stay open, and the Map does not push call home | `tests/rules/work.test.ts` | FR-13 Decision P a shift prevents stranded (strict reading) › call home fits and a shift is available: the journey goes on with both, and the Map does not push call home |
| FR-13 | [EXT] UJ-2 at 24 days in Rome is not stranded once Rome has work (Decision P, Story 5.2 batch 2) | `tests/rules/end.test.ts` | FR-11 FR-12 FR-13 UJ-2 Jonas calls home from Rome (real content) › Decision P with work in Rome (batch 2) the same situation at 24 days used goes on |
| FR-14 | The end state holds everything the summary reads: name, stamps, album, days used, money, outcome, `calledHome` (rules part, UJ-1) | `tests/rules/journeys.test.ts` | FR-6 FR-8 FR-10 FR-11 FR-21 FR-22 UJ-1 Ingrid reaches the goal (real content) › ends home after 16 days with €423, 5 stamps, 2 photos and the goal reached |
| FR-14 | The end state holds `calledHome` and goal not reached after call home (rules part, UJ-2) | `tests/rules/end.test.ts` | FR-11 FR-12 FR-13 UJ-2 Jonas calls home from Rome (real content) › calls home at 10 days: 17 days, 3 stamps, €20, goal not reached |
| FR-14 | A new journey can be started from an ended one (rules part of "New journey") | `tests/rules/travel.test.ts` | FR-4 FR-6 FR-7 FR-9 travel › rejected › rejects everything but startJourney after the journey ended |
| FR-14 | The summary shows the traveller name, stamps with destination names, the photo album, days used and money left (UJ-1) | `tests/ui/JourneySummary.test.tsx` | FR-14 UJ-1 summary, goal reached › shows the headline, the lede, Goal reached, five named stamps and the album, with no tip or tag |
| FR-14 | The summary shows "Goal reached" or "Goal not reached", and "Called home" when relevant (also FR-12, UJ-2) | `tests/ui/JourneySummary.test.tsx` | FR-14 FR-12 UJ-2 summary, called home › shows Almost there, the lede with no next-time clause, the tag, two empty slots and the called-home tip |
| FR-14 | The summary names the failure reason, "Stranded in {city} …" (copy part of FR-13) | `tests/ui/JourneySummary.test.tsx` | FR-13 FR-14 failed summary, stranded and out of days › stranded: the failed eyebrow with the city, the reason, Goal not reached and the stranded tip |
| FR-14 | The summary names the failure reason, "Out of days in {city}." (copy part of FR-13) | `tests/ui/JourneySummary.test.tsx` | FR-13 FR-14 failed summary, stranded and out of days › out of days: the reason with the city and no tip |
| FR-14 | The summary offers "New journey", which opens Start with the last name prefilled | `tests/ui/JourneySummary.test.tsx` | FR-7 FR-13 FR-14 summary in the app › New journey opens Start with the last name prefilled |
| FR-21 | A sight deducts its ticket price and adds no days | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › sights › pays both sights and adds them to the album in order |
| FR-21 | A sight is unavailable when the money left after the stay is below its price | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › sights › rejects a sight the money left cannot pay |
| FR-21 | The draft shows the money left for each sight | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › queries › measures moneyLeft from the other selected sights |
| FR-21 | Each of the 8 destinations has exactly 2 sights at €8–20 | `tests/content/content.test.ts` | NFR-7 AR-6 content › real content › has 2 sights for each destination, priced as in PRD addendum §3 |
| FR-21 | Each sight has a photo and a fact in English | `tests/content/content.test.ts` | NFR-7 AR-6 content › real content › FR-21 NFR-8 gives every sight a fact, image and licence record |
| FR-21 | Sights in a whole journey on the real content (UJ-1: Eiffel Tower and Louvre) | `tests/rules/journeys.test.ts` | FR-6 FR-8 FR-10 FR-11 FR-21 FR-22 UJ-1 Ingrid reaches the goal (real content) › ends home after 16 days with €423, 5 stamps, 2 photos and the goal reached |
| FR-22 | Each visited sight joins the album once, in order | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › sights › keeps the given order in the album |
| FR-22 | A sight already in the album cannot be chosen again | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › sights › rejects a sight already in the album |
| FR-22 | A sight in the album is marked and left out of the draft's total | `tests/rules/cityDay.test.ts` | FR-8 FR-9 FR-10 FR-21 FR-22 city day › queries › marks a sight in the album and leaves it out of the total |
| FR-22 | The album is empty at the start of a journey | `tests/rules/startJourney.test.ts` | FR-1 start a journey › starts at home with the fixture's Explorer values |
| FR-22 | The Album tab is empty at the start of a journey: one empty tile, no prints (Story 2.5) | `tests/ui/Passport.test.tsx` | Story 2.5 AC2 / FR-22 photo album › FR-22 the album is empty at the start: one wide empty tile and no prints |
| FR-22 | The Album tab shows each visited sight exactly once, in album order, with its photo and fact (Story 2.5) | `tests/ui/Passport.test.tsx` | Story 2.5 AC2 / FR-22 photo album › FR-22 shows each visited sight exactly once, in album order, with photo and fact |
| FR-22 | An album photo opens its Polaroid sheet and closes back to that print (Story 2.5) | `tests/ui/Passport.test.tsx` | Story 2.5 AC2 / FR-22 photo album › FR-22 a tap opens the Polaroid sheet; × returns focus to that print |
| FR-22 | Opening an album photo costs nothing, and Back closes only the sheet (Story 2.5, through the app) | `tests/ui/PassportApp.test.tsx` | Story 2.5 opener: Day complete → View album › FR-22 Back with a Polaroid sheet open closes only the sheet; the photo costs nothing |

## Flagged: consequences with no test yet

These consequences are UI behaviour whose screens are still in the backlog, or
[EXT]. They have no row above because no test can exist before the UI does.
When the owning story adds a test, it adds the row to the main table above,
raises that FR's count in `EXPECTED_ROWS` in `tests/traceability.test.ts`,
and removes the entry here.

| FR | Consequence | Owner |
| --- | --- | --- |
| FR-1 | Starting a new journey discards one in progress after the player confirms | [EXT] saved journeys |
| FR-9 | Every city day or sight whose cost exceeds money is shown as unavailable with the reason on screen (travel and call home are mapped above) | Story 2.4 |

## Extension FRs (not SM-1): FR-15, FR-16 and FR-25

Work (Stories 5.1 and 5.3) and the rank title (Story 5.3) are [EXT], so
FR-15, FR-16 and FR-25 are not in SM-1 and the guard does not check this
list. The tests are named by FR all the same. The Story 5.3 UI tests run in
jsdom with a TEST sequence for Tokyo (`tests/ui/workFlow.tsx`), because the
real content has no question files until 5.2; the Playwright shift test
comes with the first city's content.

| FR | Consequence | Test file | Test (`describe › it`) |
| --- | --- | --- | --- |
| FR-15 | No work anywhere while content has no question sequence (Decision O) | `tests/rules/work.test.ts` | FR-15 work a shift › offers no work anywhere while content has no question sequence (Decision O) |
| FR-15 | A shift pays €24 per correct answer and costs 1 day | `tests/rules/work.test.ts` | FR-15 work a shift › pays €24 per correct answer and costs 1 day: 4 of 5 correct gives €96 |
| FR-15 | A shift gives no stamp, no album entry and no city day | `tests/rules/work.test.ts` | FR-15 work a shift › gives no stamp, no album entry and no city day |
| FR-15 | Unavailable at home, without work, without a city day here (Decision C), with too few questions left (no partial shift) and with 0 days left, in a fixed order | `tests/rules/work.test.ts` | FR-15 work a shift › is unavailable with %s, the same in checkShift, shiftStatus and apply |
| FR-15 | An invalid choice is rejected and never throws | `tests/rules/work.test.ts` | FR-15 work a shift › rejects %s with INVALID_ANSWERS and never throws (AD-4) |
| FR-15 | The correct answer is shown after each question, only once the answer is stored (AD-3) | `tests/rules/work.test.ts` | FR-15 work a shift › shows the question without its answer, and the answer only once it is stored (AD-3) |
| FR-15 | An open shift blocks travel, a city day and call home until its last answer | `tests/rules/work.test.ts` | FR-15 FR-16 an open shift › blocks travel, a city day and call home until its last answer, in apply and in the queries |
| FR-16 | Leaving or reloading never asks an answered question again; a shift pays at most once | `tests/rules/work.test.ts` | FR-15 FR-16 an open shift › leaving the quiz or reloading never asks an answered question again, so a shift pays at most €120 |
| FR-15 | A shift that uses the last day pays every answer before the journey ends | `tests/rules/work.test.ts` | FR-15 FR-16 an open shift › a shift that uses the last day pays every answer before the journey ends |
| FR-16 | Each question is asked once; the next shift starts where the last stopped; used up gives no more work | `tests/rules/work.test.ts` | FR-16 question sequence › asks the 15 questions once each, in order, across three shifts, also after travelling away and back |
| FR-16 | Exactly 15 questions, 2 of them about the destination's sights, in a fixed order, one file per destination | `tests/content/questions.test.ts` | FR-16 Decision O question files in content › rejects %s |
| FR-15 FR-16 | UJ-3: two shifts in Tokyo pay €96 and €120, enough for Sydney | `tests/rules/work.test.ts` | FR-15 FR-16 UJ-3 Amira works two shifts in Tokyo (real content) › €240 after the Senso-ji city day, 4 and 5 correct → €456, the plane to Sydney → €156, a Sydney city day affordable |
| FR-15 | Work is offered on the city-day card only after a city day here; before it "Plan the day" stays primary with "Spend a city day here first to find work." | `tests/ui/CityDayCard.test.tsx` | FR-15 city-day card, work variant (Story 5.3) › NO_CITY_DAY_HERE: Plan the day stays primary, with the hint to spend a city day first |
| FR-15 | The card shows the shift's cost (1 day · 5 questions · up to €120) and starts it at once | `tests/ui/CityDayCard.test.tsx` | FR-15 city-day card, work variant (Story 5.3) › after a city day here: Work a shift, its cost, Start a shift and Plan another day |
| FR-15 | No work in a city without a sequence; after a city day there the card says so (D3) | `tests/ui/CityDayCard.test.tsx` | FR-15 city-day card, work variant (Story 5.3) › NO_WORK_HERE after a city day there: No work in {city} on this trip. |
| FR-16 | Used up: Start a shift is unavailable with "No more work in {city} — you've answered all 15 questions here." | `tests/ui/CityDayCard.test.tsx` | FR-15 city-day card, work variant (Story 5.3) › NO_QUESTIONS_LEFT, all 15 used: Start a shift is unavailable with its reason |
| FR-15 | No shift with 0 days left: "No days left for a shift." | `tests/ui/CityDayCard.test.tsx` | FR-15 city-day card, work variant (Story 5.3) › NOT_ENOUGH_DAYS: No days left for a shift. |
| FR-15 | UJ-3 in the app: each answer shows its feedback before "Next question"; the chips stay at the shift-start values until the result | `tests/ui/ShiftScreen.test.tsx` | FR-15 FR-16 UJ-3 a shift in Tokyo, end to end › each answer shows its feedback before Next question, and the chips stay at the shift-start values |
| FR-15 | The Shift result: "4 of 5 correct · +€96", money and day before → after, the unlock line and the work left | `tests/ui/ShiftScreen.test.tsx` | FR-15 FR-16 UJ-3 a shift in Tokyo, end to end › the result shows 4 of 5 correct · +€96, money and day before → after, the unlock line and the work left; the chips catch up |
| FR-15 | The correct answer is shown after each question: all rows lock, the pick and the right answer are named | `tests/ui/ShiftScreen.test.tsx` | FR-15 an answered question (EXPERIENCE → Answer row) › locks all four rows with aria-disabled, names the pick and the right answer, and a second tap changes nothing |
| FR-16 | A sight question links to the visited sight's polaroid and returns to the question | `tests/ui/ShiftScreen.test.tsx` | FR-15 FR-16 the sight question (You saw this in your album) › opens the Senso-ji polaroid and returns to the question |
| FR-15 | Back and Esc during a question do nothing (answers are committed) | `tests/ui/ShiftScreen.test.tsx` | FR-15 Back during a shift (EXPERIENCE → Back navigation) › browser Back and Esc do nothing on a question |
| FR-15 | A last answer that ends the journey shows the result, then the Can't-continue sheet and the summary | `tests/ui/ShiftScreen.test.tsx` | FR-13 FR-15 a last answer that ends the journey › shows the Shift result first, then the Can't-continue sheet and the summary |
| FR-15 | Call home is not pushed while a shift is available: no auto-open, both actions reachable (spec-5-1 R6) | `tests/ui/MapScreen.test.tsx` | FR-12 FR-15 Story 5.3 call home is not pushed while a shift is possible (R6) › with call home offered and a shift available, the sheet does not open by itself and both actions stay reachable |
| FR-15 | work.unlock: what the pay brought within reach (solid), or the gap to the cheapest fare (dashed) | `tests/rules/workUi.test.ts` | FR-15 work.unlock after a shift (Story 5.3) › UJ-3 first shift: €240 → €336 brings Sydney (€300) within reach |
| FR-25 | Goal reached: 5 → Tourist, 6 → Globetrotter, 7–8 → Worldbound (`config.worldboundStamps`, #148) | `tests/rules/rank.test.ts` | FR-25 rank title on the journey summary › goal reached with %i stamps gives %s |
| FR-25 | The Worldbound threshold comes from content; without it, every destination | `tests/rules/rank.test.ts` | FR-25 rank title on the journey summary › without worldboundStamps, Worldbound needs every destination |
| FR-25 | A threshold not above the goal or above the destinations is rejected | `tests/content/content.test.ts` | FR-25 Worldbound threshold (#148) › names the goal when the threshold is not above it; names the destinations when the threshold is above them |
| FR-15 FR-25 | With Work in all eight cities at €24, 7 stamps reach the goal (also with a full album), 8 never arrive home | `tests/balance/balance.test.ts` | SM-3 FR-15 FR-25 balance with Work in all eight cities (real content, #148) › 7 stamps reach the goal, also with a full photo album; 8 stamps (every destination) never arrive home (#148) |
| FR-25 | The Worldbound threshold (7) is a journey a player can make | `tests/balance/balance.test.ts` | SM-3 FR-15 FR-25 balance with Work in all eight cities (real content, #148) › the Worldbound threshold (7) is a journey a player can make |
| FR-25 | No rank title without the goal, including call home | `tests/rules/rank.test.ts` | FR-25 rank title on the journey summary › gives no title after call home (Decision N) |
| FR-25 | The title is a rules query that changes nothing | `tests/rules/rank.test.ts` | FR-25 rank title on the journey summary › changes nothing in the state |
| FR-25 | Shown on the summary as text, next to "Goal reached" | `tests/ui/JourneySummary.test.tsx` | FR-25 rank title on the summary (Story 5.3, D4) › goal reached with %i stamps: Rank: %s, as text next to Goal reached |
| FR-25 | Not shown when the goal was not reached, called home or failed | `tests/ui/JourneySummary.test.tsx` | FR-25 rank title on the summary (Story 5.3, D4) › shows no rank title when the goal was not reached, called home or failed |

## FR-20: save and resume (Story 6.1, [EXT])

FR-20 is not an SM-1 requirement, so its rows are listed here, after the
Flagged section, where `tests/traceability.test.ts` does not read them (its
guard accepts only SM-1 FRs in the main table, and `EXPECTED_ROWS` is
unchanged). The paths are written in the same `describe › it` form. The
Start confirm also covers the FR-1 [EXT] consequence flagged above
("discards one in progress after the player confirms") for a saved journey
on Start; the in-journey Menu has no "New journey" row (spec 6.1, Decisions).

| FR | Consequence | Test file | Test (`describe › it`) |
| --- | --- | --- | --- |
| FR-20 | The journey is saved after every completed action, and never after a rejected one (store part) | `tests/app/store.test.tsx` | FR-20 restore and commit (Story 6.1) › calls onCommit after accepted actions only, never for a rejection or a restore |
| FR-20 | The save is `{ schemaVersion: 1, state }` with the game state only (app part) | `tests/ui/Autosave.test.tsx` | FR-20 autosave after every accepted action › saves the new journey as { schemaVersion: 1, state } as soon as it starts |
| FR-20 | A save round-trips unchanged, also an ended journey | `tests/app/save.test.ts` | FR-20 save format › round-trips a journey in progress unchanged |
| FR-20 | Reopening with a saved journey offers "Continue journey" or "New journey"; the intro is skipped | `tests/ui/Autosave.test.tsx` | FR-20 FR-2 continue a saved journey › shows Welcome back and the card, not the form, and skips the intro without the intro flag |
| FR-20 | A saved failed journey continues to the Can't-continue sheet first, then the Journey summary | `tests/ui/Autosave.test.tsx` | FR-20 FR-2 continue a saved journey › a saved failed journey shows the Can't-continue sheet first, then the summary |
| FR-20 | Continue does not reopen the Call home sheet by itself (UI state is not restored) | `tests/ui/Autosave.test.tsx` | FR-20 FR-2 continue a saved journey › a journey where call home is offered continues without the Call home sheet opening by itself |
| FR-20 | "New journey" with a saved journey asks first; "Keep my journey" keeps it | `tests/ui/Autosave.test.tsx` | FR-20 FR-1 New journey with a saved journey asks first › Keep my journey returns to the card unchanged; the confirm focuses its title |
| FR-20 | "Start over" removes the save and the next start saves the new journey | `tests/ui/Autosave.test.tsx` | FR-20 FR-1 New journey with a saved journey asks first › Start over removes the save, prefills the name, and the next start saves the new journey |
| FR-20 | A save that cannot be read (corrupt, other version, unknown id) is rejected | `tests/app/save.test.ts` | FR-20 save format › rejects %s |
| FR-20 | An unreadable save is discarded with a message; the game does not crash | `tests/ui/Autosave.test.tsx` | FR-20 unreadable save and blocked storage › %s: removed, banner over an empty form, intro flag and name kept |
| FR-20 | Blocked storage: no card, the can't-save line, the game plays in memory | `tests/ui/Autosave.test.tsx` | FR-20 unreadable save and blocked storage › storage blocked: no card, the can't-save line, and the game plays in memory |
| FR-20 | A write that throws (quota full) keeps the game running | `tests/app/storage.test.ts` | AD-8 FR-20 saved journey storage (Story 6.1) › keeps the game running when the save write throws (quota full) |
| FR-20 | Reload in the browser at 375 × 812: Continue lands on the Map with the same city, day and money, and the next trip works | `tests/e2e/autosave.spec.ts` | reload, Continue journey: the Map at the same city, day and money; the next trip works |
| FR-20 | The playtest build never writes `worldbound.journey` | `tests/e2e-playtest/playtest.spec.ts` | AC 2, 3, 4, 7, 8, 10: UJ-1 is recorded, sent to the laptop, exported and deleted |
