---
name: 'WORLDBOUND: NOMAD'
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: 'functional core, imperative shell (pure rules engine + thin React UI)'
scope: 'The whole MVP (core + extension): rules engine, content data, UI shell, storage, tests'
status: final
created: '2026-11-13'
updated: '2026-11-24'
binds: [FR-1, FR-2, FR-3, FR-4, FR-5, FR-6, FR-7, FR-8, FR-9, FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-16, FR-17, FR-18, FR-19, FR-20, FR-21, FR-22, FR-23, FR-24, NFR-1, NFR-2, NFR-3, NFR-4, NFR-5, NFR-6, NFR-7, NFR-8, NFR-9]
sources:
  - ../../prds/prd-worldbound-nomad-2026-10-12/prd.md
  - ../../prds/prd-worldbound-nomad-2026-10-12/addendum.md
  - ../../ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md
  - ../../ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md
companions: []
---

# Architecture Spine — WORLDBOUND: NOMAD

> **Note on `../technology.md`:** that file describes the instructor's own project (Pytagoras Forlag website v2). It is an external reference, not Worldbound's architecture, and nothing in it binds this project. This spine is the architecture for Worldbound.

## Design Paradigm

**Functional core, imperative shell.** All game rules are pure TypeScript functions over an immutable `GameState`. The React UI is a thin shell. It renders state, keeps draft and presentational state, and sends committed actions to the rules. Content (destinations, routes, sights, facts) is data. It is passed into the rules and never imported by them.

| Layer | Directory | May depend on |
| --- | --- | --- |
| Content data | `content/*.json` | — |
| Content schema and loader | `src/content/` | zod, `src/rules/types.ts` |
| Rules (functional core) | `src/rules/` | nothing outside `src/rules/` |
| App shell (store, storage) | `src/app/` | `src/rules/`, `src/content/` |
| UI | `src/ui/` | `src/app/`, `src/rules/` (types and queries only), React |

```mermaid
graph TD
  UI[src/ui — React screens, sheets, copy, styles] --> APP[src/app — store, storage adapter]
  UI --> RQ[src/rules — queries and types]
  APP --> R[src/rules — apply, queries, money]
  APP --> CL[src/content — schema and loader]
  CL --> CJ[(content/*.json)]
  CL --> RT[src/rules/types.ts]
  T[tests/] --> R
  T --> CL
  T --> UI
```

## Invariants & Rules

### AD-1 — Rules are pure and isolated
- **Binds:** NFR-1, NFR-2, all rule FRs (FR-1, FR-4, FR-6 – FR-18, FR-21 – FR-23)
- **Prevents:** rule logic leaking into components, or rules that cannot run without a browser
- **Rule:** `src/rules/` imports nothing from React, the DOM, `window`, storage, `src/app/` or `src/ui/`. It never calls `Date.now()`, `Math.random()` or reads globals. An ESLint `no-restricted-imports` rule on `src/rules/**` enforces this.
- **Note (Story 1.3, Q1):** the one exception is `Intl.Segmenter`: the `no-restricted-syntax` lint selector allows non-computed `Intl.Segmenter` access and rejects every other use of `Intl` (see spec-1-3). The code uses it only as `new Intl.Segmenter("en", { granularity: "grapheme" })`, to count the traveller name in graphemes (FR-1).

### AD-2 — One mutation path: `apply`
- **Binds:** all committed actions (EXPERIENCE → State Model, commit table)
- **Prevents:** two components changing money or days in different ways
- **Rule:** game state changes only through `apply(state, action, content): Result`. `Result` is either `{ ok: true, state }` or `{ ok: false, reason }`. The actions are a closed union: `startJourney`, `travel`, `spendCityDay`, `callHome`, and [EXT] `answerQuestion` (one per question; Story 5.1 replaced the planned `startShift` · `answer` · `finishShift`, so each answer is paid and stored at once). `apply` returns a new state and never mutates its input. A rejected action leaves state unchanged (FR-6, FR-9). After every successful action, `apply` evaluates the end rules itself (arriving home, FR-7, FR-12, FR-13) and sets `outcome` and `failReason`. There is no separate "end journey" action, and the UI never decides that a journey has ended. Once `outcome` is set, every action except `startJourney` is rejected with `JOURNEY_ENDED`.

### AD-3 — The UI reads queries, never computes rules
- **Binds:** FR-4, FR-9, FR-12, FR-13, FR-21; EXPERIENCE "Queries the UI reads and never computes"
- **Prevents:** a screen showing "available" while `apply` rejects the action
- **Rule:** availability, reasons, home-unreachable warnings, call home offered, journey ended (outcome + reason) and the cost totals in the city day draft come from pure query functions in `src/rules/queries.ts`. A query and the matching `apply` share the same internal check function.

### AD-4 — Reasons are a closed set of codes
- **Binds:** FR-4, FR-9, FR-15, FR-21; copy in `src/ui/copy.ts`
- **Prevents:** free-text errors that tests and copy cannot match
- **Rule:** every rejection and unavailability carries a `ReasonCode` from one union in `src/rules/types.ts` (e.g. `NOT_ENOUGH_MONEY`, `NOT_ENOUGH_DAYS`, `NO_ROUTE`, `AT_HOME`, `ALREADY_IN_ALBUM`, `JOURNEY_ENDED`). The UI maps codes to copy, and tests assert codes, never strings.

### Rules API — what the UI may call (reference for AD-2 – AD-4)

Added 2026-11-24 (#35) so UI Stories 1.6 and 1.7 build against one listing; source of truth is the code in `src/rules/`. Story 3.1 added `callHome`, `callHomeStatus` and the end rules; [EXT] members are added by their stories: Story 5.1 (#146) added `answerQuestion`, `shiftStatus`, `nextQuestion`, `lastAnswer` and `stuckPrompt`, listed here in Story 5.3 with its `rankTitle` and `shiftUnlock`.

| Kind | Name | Module | Notes |
| --- | --- | --- | --- |
| Mutation | `apply(state \| null, action, content): Result` | `apply.ts` | The only mutation path (AD-2). The UI calls it only through `dispatch` in `src/app/store.ts`; a rejection lands in `rejection: { reason, seq }`. After every successful action except `startJourney`, `apply` runs the end rules (`evaluateEnd` in `end.ts`: home → goal, stranded, out of days), so the result already carries `outcome` and `failReason`; the UI never decides that a journey has ended. |
| Action creators | `startJourney({ name, mode? })`, `travel({ to, mode })`, `spendCityDay({ sightIds })`, `callHome()`, [EXT] `answerQuestion({ choice })` | `apply.ts` | Mode defaults to Explorer. `spendCityDay` has no `ending` field in core (AD-6's `ending` is [EXT]). `callHome` takes no payload. `answerQuestion` answers the next question here with an option index 0–3; the first answer of a shift adds its days, each right answer pays at once (spec-5-1 R3). |
| Queries | `routesFrom(state, content): RouteView[]` | `queries.ts` | Every route from the current position in content order; one `TravelOption` per mode. |
| | `cityDayStatus(state, content): CityDayStatus` | `queries.ts` | Same check as `spendCityDay` with no sights; `stayPrice` is shown even when unavailable, `null` at home. `homeUnreachable` is the FR-8 warning (#68): after this 1-day city day the fastest way home (ignoring money, FR-4) no longer fits. Warning only, never blocks, always `false` when unavailable. |
| | `cityDayPlan(state, sightIds, content): CityDayPlan` | `queries.ts` | The whole draft; `ok`/`reason` are exactly what `apply` would decide. `daysUsedAfter` is `daysUsed` after `apply(spendCityDay)` (today's `daysUsed` when the plan is rejected, `null` at home), so the UI never adds the day itself (#92). |
| | `callHomeStatus(state, content): CallHomeStatus` | `queries.ts` | `{ offered, fits, available, reason, days, stampsLost, price, daysUsedAfter }`; same check as `apply(callHome())`. The cost is given also when not offered; `stampsLost` is 0 with no stamps; `offered` is `false` once the journey has ended. |
| | `travelPreview(state, to, mode, content): TravelPreview` | `queries.ts` | `{ ok, reason, moneyAfter, daysUsedAfter, stampsAfter, outcome, failReason }` for one trip before the player confirms it (FR-6, FR-7, #71). It runs `apply(travel({ to, mode }))` and reads the result, so it is exactly what `apply` decides, including the end rules (goal, Decision N, stranded, out of days). A rejected trip gives the current values and `outcome`/`failReason` `null`. `stampsAfter` is always today's count, since travel never changes stamps. |
| | `daysTotal(state, content)`, `daysRemaining(state, content)` | `queries.ts` (re-exported from `days.ts`) | Import from `queries.ts`. |
| | [EXT] `shiftStatus(state, content): ShiftStatus` | `queries.ts` | `{ available, reason, open, answeredInShift, questionsLeft, questionsPerShift, payPerCorrect, maxPay, daysUsedAfter, homeUnreachable }` (FR-15). `available`/`reason` are the same check as `apply(answerQuestion)` (`checkShift`); values are 0 where there is no work. |
| | [EXT] `nextQuestion(state, content): QuestionView \| null` | `queries.ts` | The question the next answer is for, **without** its correct option, source or explanation; `number` is 1-based in the shift. `null` when no question can be answered. |
| | [EXT] `lastAnswer(state, content): AnswerView \| null` | `queries.ts` | After the answer is stored: `{ questionId, choice, correct, correctOption, explanation }`; `null` when the last action was not an answer here. |
| | [EXT] `stuckPrompt(state, content): "callHome" \| null` | `queries.ts` | `"callHome"` only when call home is offered and no shift is available or open here (spec-5-1 R6). The Map opens the Call home sheet by itself only on `"callHome"`; the manual buttons follow `callHomeStatus().offered`. |
| | [EXT] `rankTitle(state, content): RankTitle \| null` | `queries.ts` | FR-25: `"tourist"` / `"globetrotter"` / `"worldbound"` for a `goalReached` journey (more stamps than `goalStamps` → globetrotter, every destination → worldbound); `null` for every other outcome. A label only. |
| | [EXT] `shiftUnlock(state, content, moneyBefore): ShiftUnlock \| null` | `queries.ts` | For the Shift result (work.unlock): among fares from here that arrive by the last day, the cheapest priced above `moneyBefore` and within money (`reached: true`), else the cheapest still above money with its `gap`; `null` when none, or once the journey has ended. `moneyBefore` is the UI's snapshot at "Start a shift". |
| Input helpers | `normalizeName`, `MAX_NAME_GRAPHEMES`, `DEFAULT_TRAVELLER_NAME` | `journey.ts` | For the name field only; `apply` normalises again. |

- **`TravelOption`:** `{ mode, price, days, arrivalDay, available, reason, homeUnreachable }`. `arrivalDay` is **days used after arrival** (`daysUsed + days`), not a day label: the "Day X" label after arrival is `arrivalDay + 1` (Conventions → Days). `homeUnreachable` is a warning only, never blocks, and is always `false` when `available` is `false`.
- **`ReasonCode`** (closed union in `types.ts`, AD-4): `UNKNOWN_MODE`, `NO_JOURNEY`, `JOURNEY_ENDED`, `NO_ROUTE`, `NOT_ENOUGH_MONEY`, `NOT_ENOUGH_DAYS`, `AT_HOME`, `INVALID_SIGHTS`, `ALREADY_IN_ALBUM`, `CALL_HOME_NOT_OFFERED`, and [EXT] `NO_WORK_HERE`, `NO_CITY_DAY_HERE`, `NO_QUESTIONS_LEFT`, `INVALID_ANSWERS`, `SHIFT_IN_PROGRESS` (Story 5.1). Story 5.3 maps `NO_WORK_HERE`, `NO_CITY_DAY_HERE`, `NO_QUESTIONS_LEFT` (and `NOT_ENOUGH_DAYS` for a shift) to copy in `src/ui/workReason.ts`; `INVALID_ANSWERS` and `SHIFT_IN_PROGRESS` have no copy, because the UI only sends option indexes 0–3 and the Shift screen replaces the Map while a shift is open (a resumed shift shows only "Continue the shift"). Every member needs copy in `src/ui/copy.ts`; adding a member is a change to this listing.
- The journey end is read from state (`outcome`, `failReason`, `calledHome`); there is no separate "journey ended" query.
- The UI imports types and the members above; it does not import the internal checks (`checkTravel`, `checkCityDay`, `checkCallHome`, [EXT] `checkShift`, `evaluateEnd`, `homeUnreachableAfter`, `accommodationPrice`), so the "available" it shows cannot drift from `apply` (AD-3).

### AD-5 — Money and days are integers; one pricing function
- **Binds:** FR-6, FR-8, FR-17, FR-21, Decision E (halves round up)
- **Prevents:** float drift and two different roundings of accommodation prices
- **Rule:** money is whole euros and days are whole days, both `number` integers. The accommodation price is computed only by `accommodationPrice()` in `src/rules/money.ts`, in integer arithmetic: the cost factor and [EXT] the tier multiplier are converted once to whole hundredths (`Math.round(f * 100)`), multiplied as integers with the base price, and halves are rounded up with integer division (`Math.floor((n + 5000) / 10000)`, where `n` is base × factor × multiplier in hundredths and the core multiplier is 100). Never round a floating-point product: `50 × 1.7 × 0.7` gives `59.49999999999999`, so Sydney budget would be €59 instead of €60 (#26). Cost factors and multipliers have at most two decimals, enforced by `src/content/schema.ts`, so the conversion is exact. No other module multiplies a cost factor.

### AD-6 — The city day is one atomic action in a fixed order
- **Binds:** FR-8, FR-10, FR-21, FR-22, FR-23, Decisions F and G
- **Prevents:** sights paid before the stay, stamps given without a city day, or partial days
- **Rule:** `spendCityDay({ sightIds, ending })` applies (1) accommodation (none if `ending` is a night departure), +1 day, stamp if first city day; (2) sights in order from the remaining money; a sight already in the album is rejected with `ALREADY_IN_ALBUM` (viewing it again is UI only); (3) [EXT] night departure travel. If any step fails, the whole action is rejected.

### AD-7 — Content is passed in, validated, and keyed by stable ids
- **Binds:** NFR-7, NFR-8, FR-3, FR-5, FR-19, FR-21
- **Prevents:** rules that only work with the real content, or ids that drift between files
- **Rule:** content is JSON in `/content`, validated by zod schemas in `src/content/schema.ts` at load and in a test. Ids are lowercase kebab (`copenhagen`, `copenhagen-tivoli`). `home` is the fixed id for Bergen. Every sight and photo record carries `source`, `author` and `licence`. Rules take a `Content` object as an argument, so tests use small fixtures from `tests/fixtures/`.
- **Deviation (gh-160 D3, 2026-12-10):** the Europe inset's region data (bounds, inset frame, label side per place) is a UI constant in `src/ui/components/WorldMap.tsx`, not content. This deviates from NFR-7 and this rule; see `.docs/implementation-artifacts/spec-gh-160-map-land-and-europe-inset.md`.

### AD-8 — Persistence goes through one storage adapter
- **Binds:** FR-2, FR-20, FR-24, NFR-9; EXPERIENCE Foundation → Persistence
- **Prevents:** scattered `localStorage` calls that crash when storage is blocked
- **Rule:** only `src/app/storage.ts` touches browser storage, with every access in try/catch and a working in-memory fallback. Core stores only the intro flag and the last traveller name. [EXT] The saved journey is `{ schemaVersion, state }` under `worldbound.journey`. An unreadable or mismatched save is discarded with a message (FR-20). Since PRD Decision S (2026-12-07), the saved journey ships with the core in `v1.0-core` (Story 6.1): `src/app/save.ts` validates it, and the store saves through an `onCommit` callback, never from the rules.

### AD-9 — Copy and tokens live in one place each
- **Binds:** NFR-5, NFR-6; DESIGN.md tokens; EXPERIENCE Copy templates
- **Prevents:** hard-coded strings and colours that drift from the UX spec
- **Rule:** all player-facing text comes from template functions in `src/ui/copy.ts`, with names following the EXPERIENCE copy keys (e.g. `cityday`, `end.stranded`). All colours, spacing and type sizes come from CSS custom properties in `src/ui/styles/tokens.css` (light + dark), mirroring the DESIGN.md tokens. Components use CSS Modules and no UI kit.

### AD-10 — Tests are traceable to requirements
- **Binds:** SM-1, SM-2, SM-3, SM-5, NFR-2
- **Prevents:** test suites that cannot show which requirement they prove
- **Rule:** each rules test `describe` block starts with its FR id (`describe('FR-8 city day', …)`). UJ-1 and UJ-2 are scripted rules tests and Playwright e2e tests on a 375 × 812 viewport. SM-3 is an automated balance test over the real content. A pull request names its story id and the FR ids it covers.

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| Language | English in code, identifiers, comments, content and UI (NFR-6). Commit messages and logs may be Norwegian. |
| Naming | Files `camelCase.ts`; React components `PascalCase.tsx`, one per file; action types `camelCase` verbs; content ids lowercase kebab; transport modes `'plane' \| 'train' \| 'bus'`. |
| Glossary | Type and function names use PRD glossary terms: `journey`, `cityDay`, `stamp`, `callHome`, `photoAlbum`, `daysUsed`. Never synonyms such as "trip", "visit", "points". |
| Days | State stores `daysUsed`. "Day X of N" is derived (X = daysUsed + 1, capped). `daysRemaining = modeDays − daysUsed`. |
| Ordering | Stamps and album entries are ordered arrays of `{ id, day }`. "Most recently earned stamp" = last element (FR-12). |
| Formatting | Prettier defaults; ESLint recommended + typescript-eslint; `strict: true` in tsconfig. |
| Errors | Rules never throw for player actions. A thrown error means a bug or invalid content and is caught by a top-level React error boundary in `src/ui/`, which shows a fallback screen with copy from `src/ui/copy.ts` (never a blank page). A boundary only catches errors thrown during render, so `loadContent()` is called inside the component tree under the boundary (for example a lazy initialiser in the app provider), never at module scope, where a `ContentError` would throw before `createRoot().render()`. `ContentError.problems` is logged to the console for developers. Owned by Story 1.3 (#17, #24). |

## Stack

| Name | Version |
| --- | --- |
| Node.js (dev only) | ^22.22.2 \|\| ^24.15.0 \|\| ≥ 26 (tested with 26.8.1; raised 2026-11-16: ESLint 10.15 and jsdom 31 need it) |
| TypeScript | 6.0.x (not 7: typescript-eslint supports < 6.1) |
| Vite | 8.3 |
| React / React DOM | 19.3 |
| @vitejs/plugin-react | 6.3 |
| zod | 4.6 |
| Vitest | 5.1 |
| @testing-library/react | 16.3 |
| Playwright (@playwright/test) | 1.65 |
| ESLint / typescript-eslint / Prettier | 10.15 / 8.73 / 3.10 |

Versions were checked against the npm registry on 2026-11-13 (Node floor and ESLint rechecked 2026-11-16, Story 1.1; typescript-eslint raised to 8.73 on 2026-11-19, #18).

The stack and paradigm were proposed by the AI agent as a technical recommendation and confirmed by the team in Thomas Rothe's review of PR #4 (changes requested 2026-11-15; approved 2026-11-16): "Jeg støtter Vite 8 + React 19 + TypeScript 6.0 og den foreslåtte arkitekturen."

## Structural Seed

```text
/                      # repo root = app root
  content/             # game data (NFR-7): config.json, destinations.json, routes.json, sights.json; [EXT] questions/*.json
  public/assets/       # sights/, streets/, map/, brand/, icons/ ([EXT] sounds/) — paths per EXPERIENCE → Content Assets
  src/
    rules/             # functional core: types.ts, apply.ts, queries.ts, money.ts, days.ts, journey.ts, travel.ts, cityDay.ts, callHome.ts, end.ts; [EXT] work.ts, shiftOpen.ts
    content/           # schema.ts (zod), load.ts
    app/               # store.ts (useReducer around apply), content.tsx (useContent), storage.ts (the one adapter, AD-8), save.ts (the saved journey, 6.1)
    ui/                # App.tsx, screens/, sheets/, components/, hooks/ (useBackToClose, usePolaroidSheet, useDocumentTitle), map/land.ts (generated), styles/ (tokens.css), copy.ts;
                       #   cityDayReason.ts, workReason.ts, dayLabel.ts: small copy pickers shared by several screens (they pick a string, the reason comes from a query, AD-3)
    playtest/          # the optional playtest build only (Story 4.6, `npm run build:playtest`); not in the game build
    main.tsx
  tests/
    rules/             # one file per FR group, FR ids in describe()
    content/           # schema validation of real content
    balance/           # SM-3
    ui/                # component tests (Testing Library)
    e2e/               # Playwright: UJ-1, UJ-2 and the screens at 375 px; shared steps in helpers.ts
    fixtures/          # small content sets and fixed game states
  tools/               # generator scripts; tools/map/build-land.mjs writes src/ui/map/land.ts
  .docs/               # planning artifacts (BMAD), process docs
  .logs/               # session logs
```

Map land (gh-160): the land shapes are not an asset in `public/assets/map/`. They are Natural Earth path data generated into `src/ui/map/land.ts` by `tools/map/build-land.mjs`.

```mermaid
erDiagram
  CONTENT ||--o{ DESTINATION : has
  CONTENT ||--o{ ROUTE : has
  DESTINATION ||--|{ SIGHT : "has 2"
  ROUTE }o--|| PLACE_A : connects
  ROUTE }o--|| PLACE_B : connects
  ROUTE ||--|{ MODE_OPTION : offers
  GAMESTATE ||--o{ STAMP : "ordered"
  GAMESTATE ||--o{ ALBUM_ENTRY : "ordered"
  STAMP }o--|| DESTINATION : for
  ALBUM_ENTRY }o--|| SIGHT : for
```

`GameState` fields follow EXPERIENCE → State Model: mode, travellerName, position, money, daysUsed, stamps, album, per-destination city-day count, calledHome, outcome and failReason, plus [EXT] tier and night flag per destination and the question index.

```mermaid
graph LR
  Dev[npm run dev] --> Browser
  Build[npm run build] --> Dist[dist/ static files] --> Preview[npm run preview / any static host]
```

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-1 start, FR-2 intro | `rules/apply.ts` (startJourney), `ui/screens/Start`, `app/storage.ts` | AD-2, AD-8 |
| FR-3 map, FR-5 fact card | `ui/screens/Map`, `ui/sheets/Arrival`, `content/destinations.json` | AD-7, AD-9 |
| FR-4 routes, warnings | `rules/queries.ts`, `rules/travel.ts`, `ui/sheets/RouteSheet` | AD-3, AD-4 |
| FR-6, FR-7 travel | `rules/travel.ts` | AD-2, AD-5 |
| FR-8, FR-10, FR-21, FR-22 city day, stamps, sights, album | `rules/cityDay.ts`, `ui/screens/CityDay`, `ui/screens/DayComplete` | AD-5, AD-6 |
| FR-9 money ≥ 0 | all `apply` paths | AD-2, AD-4 |
| FR-11, FR-13, FR-14 goal, end, summary | `rules/end.ts`, `ui/screens/Summary`, `ui/sheets/CantContinue` | AD-3 |
| FR-12 call home | `rules/callHome.ts`, `ui/sheets/CallHome` | AD-2, AD-3 |
| [EXT] FR-15 – FR-20, FR-23, FR-24 | new rules modules + content files, same pattern | AD-1 – AD-8 |
| SM-1, SM-3 | `tests/rules`, `tests/balance` | AD-10 |

## Deferred

- **Hosting (updated 2026-12-07, PRD Decision S):** the README run path stays local (`npm run dev`), which is all NFR-3 requires. In addition, a GitHub Actions workflow publishes the normal build of `main` to GitHub Pages at `https://ibe160-2026.github.io/G113-rothe-storum/` (enabled by the course staff with build type "workflow", #141). It is a static build with no server, keys or secrets (NFR-3, NFR-9). The site is served from a sub-path, so Vite's `base` is set for the Pages build only; the local run and the tests are unchanged. The playtest build (`--mode playtest`) is never published. **Storage on Pages:** browser storage is per origin, and `ibe160-2026.github.io` is shared by every Pages site in the organisation. All of the game's keys therefore stay under the `worldbound.*` prefix (AD-8), and autosave (6.1) never reads or clears keys outside it.
- **Playtest build** (2026-11-30, Story 4.6, PRD Decision Q): `vite build --mode playtest` adds `src/playtest/`, lazy-loaded only in that mode, so the normal build is unchanged. AD-8 holds: the playtest record is read and written through `src/app/storage.ts`. In playtest mode only, a preview-server plugin (`tools/playtest/server.ts`, loaded by `vite.config.ts` in that mode) receives the record from the phone and writes it outside the repository (`~/Documents/Worldbound-playtest/records/`). The optional observation sheet page is served by the same plugin and answers only on the laptop itself (loopback). Hosting is still optional; the playtest runs on the laptop preview, opened on the player's own phone where possible or on the facilitator's phone.
- **CI:** updated 2026-11-18 (#25): GitHub Actions (`.github/workflows/ci.yml`) runs lint, test and build on every PR and on pushes to `main`. E2e stays local until Story 4.2. Originally deferred ("add CI only if time allows"); added after the PR #21 walkthrough showed that content validation only protects `main` if `npm test` runs before every merge.
- **[EXT] save schema migration:** v1 discards any save whose `schemaVersion` differs. Migrations wait until there is a second version.
- **[EXT] sound file format:** chosen when FR-24 starts.
- **AI travel assistant:** fully deferred (PRD OQ4). If it is added, it must follow NFR-3 (optional, mock in tests) and sits outside `src/rules/`.
- **Visual details** (map drawing, illustrations, logo vector): owned by DESIGN.md and EXPERIENCE.md, not by this spine.
