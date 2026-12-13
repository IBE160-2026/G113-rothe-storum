# G113 — Worldbound

Gruppeprosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng).

Repoet inneholder gruppens applikasjon og dokumentasjon av utvikling, testing og kvalitetssikring med KI.

## Medlemmer

- Thomas Rothe (GitHub: ThomasRothe88)
- Christian Storum (GitHub: Albion812)

## Arbeidsdeling

| Område                                                                                                                    | Ansvarlig |
| ------------------------------------------------------------------------------------------------------------------------- | --------- |
| Planlegging, regler (`src/rules/`), innhold (`content/`), prosjektoppsett, CI og regeltester                              | Christian |
| UX-spesifikasjon for kjerneskjermer og UI (`src/ui/`): Story 1.5–1.7, 2.3, 2.4, e2e-tester (4.2) og tilgjengelighet (4.3) | Thomas    |
| UI: Polaroid-komponentene og Story 2.5, 3.2 og 3.3                                                                        | Christian |
| Playtest og testrapport (4.4), README og repo-sjekk (4.5)                                                                 | Begge     |

Hver PR reviewes av det andre medlemmet før merge, og hvert medlem logger sine KI-økter i sin egen mappe under [`.logs/`](.logs/). Fordelingen ble bestemt i [#5](https://github.com/IBE160-2026/G113-rothe-storum/issues/5) og justert 2026-11-27 i [#11](https://github.com/IBE160-2026/G113-rothe-storum/issues/11). Den fullstendige tabellen med reviewer per område står i [sprintplanen](.docs/implementation-artifacts/sprint-plan.md#team-split-agreed-in-review-of-pr-4).

[`sprint-status.yaml`](.docs/implementation-artifacts/sprint-status.yaml) oppdateres bare på `main` etter merge, i en egen commit («docs: sprint status, X done (#N merged)»). PR-grener endrer ikke fila, heller ikke `last_updated`, fordi parallelle PR-er ellers får mergekonflikt ([#104](https://github.com/IBE160-2026/G113-rothe-storum/issues/104)). Regelen ligger i `_bmad/custom/bmad-build.toml` og `_bmad/custom/bmad-code-review.toml`, så BMAD-skillene følger den.

## Getting started

WORLDBOUND: NOMAD is a mobile-first browser travel game built with Vite, React and TypeScript. It runs locally; no `.env` file, API keys or accounts are needed. An online edition of `main` is published to GitHub Pages at https://ibe160-2026.github.io/G113-rothe-storum/ by [`.github/workflows/pages.yml`](.github/workflows/pages.yml), after the same lint and tests as CI.

![Three phone screens: the Map in Bergen with the passport strip and the routes, the arrival card in Copenhagen with its street drawing and fact, and Day complete with the Copenhagen stamp and the first album photo](.docs/readme/worldbound-screens.png)

**The game (PRD §1):** you leave Bergen with €1,500 and 30 days, travel between eight world destinations by plane, train or bus, and have to collect five passport stamps and be home before the days run out. Every choice trades time against money. The journey is saved in the browser after every move (Story 6.1, FR-20), so a reload or a closed tab offers "Continue journey" on the Start screen; nothing leaves the device. It is made for players on the phone they already carry, and for the course: the rules are small, deterministic and tested, and the content is reviewable data.

**Built with:** Vite, React 19 and TypeScript; Vitest and Testing Library for unit and component tests, Playwright for end-to-end tests, ESLint and Prettier, and GitHub Actions for CI. Developed with Claude Code and the BMAD method (see How we work below).

**Status (12 December 2026):** the core game (Epics 1–4: start, map, travel, arrival, city days, stamps, Passport and album, Call home, Can't-continue, Journey summary, new journey), autosave (Story 6.1), Work in all eight cities (Epic 5) and the online edition are on `main` and tested. The human playtest with five first-time players was run on 2 December (Story 4.4, [`playtest-report.md`](.docs/test-report/playtest-report.md)): all five finished without help (SM-2 pass), but only one chose a route because of the days (SM-2b fail). The 30 days are kept as a documented deviation (PRD Decision R). A person outside the team followed this README on Windows on 12 December (Story 4.5, [`readme-run-2026-12-12.md`](.docs/test-report/readme-run-2026-12-12.md)): the README had no clone step and no order of steps, so the run needed help and did not meet the 10-minute goal; Quick start below was added after that run. Still to come before submission is the reflection report. What is done is tracked in [`sprint-status.yaml`](.docs/implementation-artifacts/sprint-status.yaml) (updated on `main` after each merge); the current state, the known limitations and the steps to submission are in [`release-readiness.md`](.docs/implementation-artifacts/release-readiness.md).

### Prerequisites

- Git, to clone the repository (`git --version` shows it is installed)
- Node.js `^22.22.2 || ^24.15.0 || >=26` (tested with 26.8.1 and 24.21.0)
- npm (bundled with Node.js; tested with 11.19.0)
- To play: a current browser (Chrome ≥ 107, Safari ≥ 16, Firefox ≥ 125). The floor comes from `Intl.Segmenter` (counts the traveller name in graphemes; Firefox ≥ 125) and Vite's default build target (baseline-widely-available; Chrome ≥ 107, Safari ≥ 16).

On Windows, PowerShell may refuse to run `npm` ("running scripts is disabled on this system"). Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then open a new terminal.

### Quick start

**Just want to play?** Open https://ibe160-2026.github.io/G113-rothe-storum/ in a browser. Nothing to install.

To run the game on your own machine and run the tests, use a terminal and run these one at a time:

1. Get the code and go into its folder:

   ```sh
   git clone https://github.com/IBE160-2026/G113-rothe-storum.git
   cd G113-rothe-storum
   ```

2. Install: `npm install`
3. Play: `npm run dev`, then open http://localhost:5173 in a browser. Stop the game server with `Ctrl+C` (or `q` and Enter) in the terminal.
4. Run the tests:

   ```sh
   npx playwright install chromium   # once, a browser for the end-to-end tests
   npm test                          # unit and component tests
   npm run test:e2e                  # end-to-end tests in a browser (a few minutes)
   ```

That is all a new player or examiner needs. The other commands under Scripts are for development, and the sections below explain each step.

### Install

```sh
npm install
npx playwright install chromium   # one-time browser download for the end-to-end tests
```

On macOS 13, Playwright has no Chromium build, so `npx playwright install chromium` fails. Install Google Chrome instead and run the end-to-end tests with `PW_CHANNEL=chrome npm run test:e2e`.

npm 11 may print `npm warn install-scripts … approve <pkg>`. No action is needed: the app, the tests and the build do not depend on those scripts.

Checked on 2026-12-06 from a fresh clone of `main` (`26461b3`) on macOS 13 (Node 24.21.0, npm 11.19.0): `npm install`, `npm test` (684), `npm run build`, `npm run lint` and `PW_CHANNEL=chrome npm run test:e2e` (57) all pass in about 2.5 minutes with a warm npm cache. Checked by Claude Code. On 2026-12-12 a person outside the team ran it on Windows 11 with no README clone step and no order of steps; Quick start was added after that run ([README run report](.docs/test-report/readme-run-2026-12-12.md), Story 4.5, AC1).

### Scripts

| Command            | What it does                                                         |
| ------------------ | -------------------------------------------------------------------- |
| `npm run dev`      | Starts the dev server at http://localhost:5173                       |
| `npm run build`    | Type-checks (`tsc -b`) and builds to `dist/`                         |
| `npm run preview`  | Serves the built `dist/` at http://localhost:4173                    |
| `npm test`         | Runs unit and component tests (Vitest)                               |
| `npm run test:e2e` | Builds, serves and runs the Playwright tests (mainly 375 × 812)      |
| `npm run lint`     | Runs ESLint (zero warnings allowed) and checks formatting (Prettier) |

### Project structure

```text
content/         game data as JSON (places, routes, sights, values)
public/assets/   images (sight and street drawings)
src/rules/       pure game rules; imports nothing outside itself (enforced by ESLint)
src/content/     content schema and loader
src/app/         state store and browser storage adapter
src/ui/          React screens, sheets, components, copy.ts and styles/tokens.css
tests/           rules, content, balance, app, ui, e2e and fixtures
tools/           the scripts that draw the sight and street images and build the map's land shapes (see the credits below)
.docs/           planning (brief, PRD, UX, architecture, epics), story specs and test reports
.logs/           one folder per team member with the log of every AI session
_bmad/           the BMAD method's configuration; the BMAD skills are in .claude/skills/
```

The UX folder keeps the team's earlier pitch deck (`.docs/planning-artifacts/ux-designs/…/imports/*.pptx`): the logo and colours of the design were taken from it, and the UX documents link to it.

### Tests

| Where                        | What                                                                                              | Run                |
| ---------------------------- | ------------------------------------------------------------------------------------------------- | ------------------ |
| `tests/rules/`               | Every testable rule consequence of the PRD, named by FR id (`describe("FR-8 …")`)                 | `npm test`         |
| `tests/balance/`             | The balance requirement SM-3: which journeys can reach the goal with the real content             | `npm test`         |
| `tests/content/`             | The real content files against their schemas                                                      | `npm test`         |
| `tests/app/`                 | The journey store and the browser storage adapter (intro flag, last name)                         | `npm test`         |
| `tests/ui/`                  | Screens and sheets with Testing Library, through the real store and rules                         | `npm test`         |
| `tests/traceability.test.ts` | That every FR in the [FR test map](.docs/test-report/fr-test-map.md) points at a test that exists | `npm test`         |
| `tests/e2e/`                 | The app in a browser (Playwright), mainly at 375 × 812, plus 320 px and 200 % text                | `npm run test:e2e` |

Run one file with `npx vitest run tests/rules/travel.test.ts`, or one e2e spec with `npx playwright test travel`. `npm run test:e2e` builds the app first and serves it on port 4173, so stop any running `npm run preview` before you start it.

GitHub Actions ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs `npm run lint`, `npm test` and `npm run build` on every pull request and on pushes to `main`, and, in a separate `e2e` job, `npm run test:e2e` with Playwright's Chromium (phone and desktop) and WebKit (the whole journeys on a phone); a failed run uploads its traces and screenshots (Story 4.2). WebKit runs locally only with `PW_WEBKIT=1` where Playwright supports it, not on macOS 13.

### Editing game content

Places, routes, sights and core values live in `content/config.json`, `content/destinations.json`, `content/routes.json` and `content/sights.json`. These files are the source of truth for game values. Edit them, then run `npm test`: the content test validates them against the schemas in `src/content/schema.ts`. Invalid content fails with a `ContentError` that names the file and path, for example `routes.json: routes[1].between[1]: unknown place id "parris"`. All problems are listed together in one error. The checks for duplicates and self routes run as soon as the file they read is valid. The check for unknown place ids in routes needs both `destinations.json` and `routes.json` to be valid, so fixing a schema error in one of them can reveal an unknown id on the next run. The same holds for a sight's `destId`, which needs both `destinations.json` and `sights.json` to be valid. So does the rule that every destination has exactly 2 sights. Facts must end in `.`, `!` or `?`; a destination fact has 2–3 sentences (at most 320 characters) and a sight fact 1–2 (at most 200). Sentences are counted at each `.`, `!` or `?` followed by a space. Because that count cannot handle them, the schema rejects curly quotes, ellipses, en and em dashes, and common abbreviations with a dot (`St.`, `Dr.`, `U.S.`, `c.`, `e.g.` and similar): write "Saint", "US" or "circa" instead. A sight's `image` must be `assets/sights/<id>.svg` or `.webp`. Loading checks only the path; the content test (`npm test`) checks that every image file exists in `public/assets/sights/` with its exact name.

The trivia questions for work (FR-15, FR-16) live in `content/questions/<destId>.json`, one file per city with work; a city without a file has no work. Each file has exactly 15 questions (`<destId>-q01` … `q15`, in order), each with 4 distinct `options`, a `correct` index and a `source` URL. Exactly 2 questions name different sights of the city with `sightId`, and their answer must appear in that sight's `fact`. Each file also has exactly 3 `pictures` (`id`, `image` = `assets/quiz/<destId>-<id>.svg`, `imageAlt` of at most 120 characters, `source`, `author`, `licence`). Every picture is named by at least one question's `picture`, and a sight question names none, because it shows its sight's drawing. New questions go through the two-agent fact check and Christian's row check (NFR-8, Decision T); the review tables are in [`.docs/content-review/`](.docs/content-review/).

#### Adding a destination

The content files are validated strictly, so a new destination (for example Madrid or Cape Town, FR-19) needs all of this in the same change, or `npm test` and CI fail and the app shows a content error on start:

1. `content/destinations.json`: a lowercase kebab `id`, `name`, three-letter `iata`, `lat`, `lon`, `costFactor` (at most two decimals), `stampAngle` (whole degrees from -12 to 9), a 2–3 sentence `fact` and `streetDrawing` (`assets/streets/<id>.svg`).
2. `content/sights.json`: exactly 2 sights with ids `{destId}-{slug}`, whole-euro prices 8–20, a 1–2 sentence `fact`, `image`, an `imageAlt` starting with "Line drawing of" (for drawings), and `source`, `author` and `licence`.
3. `public/assets/sights/`: one image file per sight, named exactly as its `image` path. An SVG drawing uses `viewBox="0 0 800 600"`, starts with the theme `<style>` block and strokes in `currentColor`.
4. `public/assets/streets/<id>.svg`: the street drawing behind the Arrival fact card. It uses `viewBox="0 0 375 520"`, starts with the theme `<style>` block, strokes in `currentColor` and has no visible fills (fills only inside `<mask>`). Draw it after a reference photo with a script in [`tools/street-drawings/`](tools/street-drawings/), and add `streetSource`, `streetAuthor` and `streetLicence` to the destination.
5. `content/routes.json`: at least one route that connects the destination to the network.
6. Facts and images go through the fact-check process (NFR-8, see below).
7. `tests/content/content.test.ts`: two tests list the destinations by id ("loads home as Bergen and exactly 8 destinations" and the table of stamp angles). Add the new id to both, or `npm test` fails although every step above is done.

### Content and image credits

The sight images in `public/assets/sights/` are SVG line drawings by Claude (Anthropic). Each one was drawn line by line after a reference photo on Wikimedia Commons, so it is a derivative work of that photo. The scripts that draw them are in [`tools/sight-drawings/`](tools/sight-drawings/), and each script names its reference photo at the top. The photos themselves are not in the repository.

- A drawing made after a CC BY, CC BY-SA or Free Art License photo is licensed **CC BY-SA 4.0** and credits the photographer.
- A drawing made after a public-domain or CC0 photo is released under **CC0 1.0 (AI-generated; any rights waived by the Worldbound team)**. The photo is still named.

Each sight in `content/sights.json` records the photo page as `source`, `"Claude (AI), after a photo by …"` as `author`, and the drawing's `licence`.

| Sight                 | Drawing licence | Reference photo (Wikimedia Commons)                                                                                                                                                                                                                                                                        | Photographer      | Photo licence |
| --------------------- | --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | ------------- |
| Tivoli Gardens        | CC0 1.0         | [Tivoli Copenhagen Main Entrance.jpg](https://commons.wikimedia.org/wiki/File:Tivoli_Copenhagen_Main_Entrance.jpg)                                                                                                                                                                                         | Sissew            | Public domain |
| Nyhavn canal tour     | CC BY-SA 4.0    | [Colourful façades - Nyhavn (Panorama) (34784192335).jpg](<https://commons.wikimedia.org/wiki/File:Colourful_fa%C3%A7ades_-_Nyhavn_(Panorama)_(34784192335).jpg>)                                                                                                                                          | Jorge Láscar      | CC BY 2.0     |
| Eiffel Tower          | CC0 1.0         | [Eiffel Tower, full-view looking toward the Trocadero, Exposition Universal, 1900, Paris, France.jpg](https://commons.wikimedia.org/wiki/File:Eiffel_Tower,_full-view_looking_toward_the_Trocadero,_Exposition_Universal,_1900,_Paris,_France.jpg)                                                         | unknown           | Public domain |
| Louvre                | CC BY-SA 4.0    | [Cour Napoléon at night - Louvre.jpg](https://commons.wikimedia.org/wiki/File:Cour_Napol%C3%A9on_at_night_-_Louvre.jpg)                                                                                                                                                                                    | Benh LIEU SONG    | CC BY 2.5     |
| Tower of London       | CC BY-SA 4.0    | [Tower of London viewed from the River Thames.jpg](https://commons.wikimedia.org/wiki/File:Tower_of_London_viewed_from_the_River_Thames.jpg)                                                                                                                                                               | Bob Collowan      | CC BY-SA 3.0  |
| British Museum        | CC BY-SA 4.0    | [Exterior of the British Museum-London.jpg](https://commons.wikimedia.org/wiki/File:Exterior_of_the_British_Museum-London.jpg)                                                                                                                                                                             | Yair Haklai       | CC BY-SA 4.0  |
| Colosseum             | CC BY-SA 4.0    | [Rome Colosseum exterior panorama.jpg](https://commons.wikimedia.org/wiki/File:Rome_Colosseum_exterior_panorama.jpg)                                                                                                                                                                                       | Nicholas Hartmann | CC BY-SA 4.0  |
| Vatican Museums       | CC0 1.0         | [Vatican museums, spiral staircase from above - by gnuckx (11641068154).jpg](<https://commons.wikimedia.org/wiki/File:Vatican_museums,_spiral_staircase_from_above_-_by_gnuckx_(11641068154).jpg>)                                                                                                         | gnuckx            | CC0           |
| Topkapı Palace        | CC BY-SA 4.0    | [Bâb-üs Selâm.jpg](https://commons.wikimedia.org/wiki/File:B%C3%A2b-%C3%BCs_Sel%C3%A2m.jpg)                                                                                                                                                                                                                | Maksym Kozlenko   | CC BY-SA 4.0  |
| Galata Tower          | CC BY-SA 4.0    | [Istanbul asv2020-02 img48 Galata Tower.jpg](https://commons.wikimedia.org/wiki/File:Istanbul_asv2020-02_img48_Galata_Tower.jpg)                                                                                                                                                                           | A.Savin           | FAL           |
| Statue of Liberty     | CC BY-SA 4.0    | [New York City (New York, USA), Statue of Liberty -- 2012 -- 6818.jpg](<https://commons.wikimedia.org/wiki/File:New_York_City_(New_York,_USA),_Statue_of_Liberty_--_2012_--_6818.jpg>)                                                                                                                     | Dietmar Rabich    | CC BY-SA 4.0  |
| Empire State Building | CC BY-SA 4.0    | [Looking Up at Empire State Building.JPG](https://commons.wikimedia.org/wiki/File:Looking_Up_at_Empire_State_Building.JPG)                                                                                                                                                                                 | BigMac            | CC BY-SA 3.0  |
| Senso-ji              | CC0 1.0         | [Kaminarimon1500.jpg](https://commons.wikimedia.org/wiki/File:Kaminarimon1500.jpg)                                                                                                                                                                                                                         | unknown           | Public domain |
| Tokyo Skytree         | CC BY-SA 4.0    | [Asahi Breweries headquarters building with the Asahi Flame and Skytree at blue hour with full moon, Sumida-ku, Tokyo, Japan.jpg](https://commons.wikimedia.org/wiki/File:Asahi_Breweries_headquarters_building_with_the_Asahi_Flame_and_Skytree_at_blue_hour_with_full_moon,_Sumida-ku,_Tokyo,_Japan.jpg) | Basile Morin      | CC BY-SA 4.0  |
| Sydney Opera House    | CC BY-SA 4.0    | [Sydney Opera House from Circular Quay, 2023, 01.jpg](https://commons.wikimedia.org/wiki/File:Sydney_Opera_House_from_Circular_Quay,_2023,_01.jpg)                                                                                                                                                         | Kgbo              | CC BY-SA 4.0  |
| Harbour Bridge        | CC BY-SA 4.0    | [Sydney Harbour Bridge night.jpg](https://commons.wikimedia.org/wiki/File:Sydney_Harbour_Bridge_night.jpg)                                                                                                                                                                                                 | Diliff            | CC BY-SA 3.0  |

The British Museum drawing also follows the overall layout of [British Museum - panoramic (20496222784).jpg](<https://commons.wikimedia.org/wiki/File:British_Museum_-_panoramic_(20496222784).jpg>) by Elliott Brown (CC BY-SA 2.0).

When a photo replaces a drawing, save it at the same path (or as `.webp` and update `image`), record its source page, author and licence in `sights.json`, and update this table. Photos must come from Wikimedia Commons, Unsplash or Pexels, or be AI-generated, and are never hotlinked.

The street drawings in `public/assets/streets/` (behind the Arrival fact card) are SVG line drawings by Claude (Anthropic), made the same way: one script per street in [`tools/street-drawings/`](tools/street-drawings/), drawn after a reference photo on Wikimedia Commons, with the same licence rule. Each destination in `content/destinations.json` records the photo page as `streetSource`, the author as `streetAuthor` and the drawing's `streetLicence`. The table of photos, photographers and licences is in [`public/assets/streets/README.md`](public/assets/streets/README.md).

The quiz drawings in `public/assets/quiz/` (Story 5.2, three per city with work) are made the same way and follow the same licence rule: one script per drawing, `tools/sight-drawings/quiz-<destId>-<id>.py`, which names its reference photo at the top. The process and the brief for the design subagents are in [`tools/sight-drawings/QUIZ-PICTURES.md`](tools/sight-drawings/QUIZ-PICTURES.md). Each question file in `content/questions/` records them under `pictures`, with `source`, `author` and `licence` as for the sights. The two sight questions of a city show that sight's own drawing, credited above.

| Quiz drawing                    | Question       | Drawing licence | Reference photo (Wikimedia Commons)                                                                                                                                                                                                                           | Photographer                   | Photo licence               |
| ------------------------------- | -------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | --------------------------- |
| `copenhagen-deer.svg`           | copenhagen-q05 | CC BY-SA 4.0    | [Fallow Deer Buck - Margam Deer Park - geograph.org.uk - 2631547.jpg](https://commons.wikimedia.org/wiki/File:Fallow_Deer_Buck_-_Margam_Deer_Park_-_geograph.org.uk_-_2631547.jpg)                                                                            | Mick Lobb                      | CC BY-SA 2.0                |
| `copenhagen-wienerbrod.svg`     | copenhagen-q06 | CC BY-SA 4.0    | [Spandauer med creme.JPG](https://commons.wikimedia.org/wiki/File:Spandauer_med_creme.JPG)                                                                                                                                                                    | Nillerdk                       | CC BY 3.0                   |
| `copenhagen-round-tower.svg`    | copenhagen-q10 | CC BY-SA 4.0    | [Kopenhagen (DK), Runder Turm -- 2017 -- 1614.jpg](<https://commons.wikimedia.org/wiki/File:Kopenhagen_(DK),_Runder_Turm_--_2017_--_1614.jpg>)                                                                                                                | Dietmar Rabich                 | CC BY-SA 4.0                |
| `paris-rooster.svg`             | paris-q04      | CC BY-SA 4.0    | [Rooster portrait, France.jpg](https://commons.wikimedia.org/wiki/File:Rooster_portrait,_France.jpg)                                                                                                                                                          | Clément Bardot                 | CC BY-SA 4.0                |
| `paris-macaron.svg`             | paris-q07      | CC BY-SA 4.0    | [Stacked macarons, Paris 2010.jpg](https://commons.wikimedia.org/wiki/File:Stacked_macarons,_Paris_2010.jpg)                                                                                                                                                  | Betsy Weber                    | CC BY 2.0                   |
| `paris-notre-dame.svg`          | paris-q08      | CC BY-SA 4.0    | [NotreDameDeParis.jpg](https://commons.wikimedia.org/wiki/File:NotreDameDeParis.jpg)                                                                                                                                                                          | Sanchezn                       | CC BY-SA 3.0                |
| `tokyo-onigiri.svg`             | tokyo-q01      | CC0 1.0         | [Onigiri 002.jpg](https://commons.wikimedia.org/wiki/File:Onigiri_002.jpg)                                                                                                                                                                                    | Ocdp                           | CC0                         |
| `tokyo-tanuki.svg`              | tokyo-q04      | CC BY-SA 4.0    | [Nyctereutes procyonoides viverrinus - juvenile - Miyajima, Japan - 20071002-03.jpg](https://commons.wikimedia.org/wiki/File:Nyctereutes_procyonoides_viverrinus_-_juvenile_-_Miyajima,_Japan_-_20071002-03.jpg)                                              | Micha L. Rieser                | CC BY-SA 3.0                |
| `tokyo-shinkansen.svg`          | tokyo-q07      | CC BY-SA 4.0    | [Shinkansen Zero 0系新幹線 (2144737199).jpg](<https://commons.wikimedia.org/wiki/File:Shinkansen_Zero_0%E7%B3%BB%E6%96%B0%E5%B9%B9%E7%B7%9A_(2144737199).jpg>)                                                                                                | Yamaguchi Yoshiaki             | CC BY-SA 2.0                |
| `london-borough-market.svg`     | london-q01     | CC BY-SA 4.0    | [Borough Market - geograph.org.uk - 3200051.jpg](https://commons.wikimedia.org/wiki/File:Borough_Market_-_geograph.org.uk_-_3200051.jpg)                                                                                                                      | Stephen Armstrong              | CC BY-SA 2.0                |
| `london-tube.svg`               | london-q07     | CC0 1.0         | [Why London Underground is nicknamed The Tube.jpg](https://commons.wikimedia.org/wiki/File:Why_London_Underground_is_nicknamed_The_Tube.jpg)                                                                                                                  | SPSmiler                       | Public domain               |
| `london-ravens.svg`             | london-q09     | CC BY-SA 4.0    | [Jubilee and Munin, Ravens, Tower of London 2016-04-30.jpg](https://commons.wikimedia.org/wiki/File:Jubilee_and_Munin,_Ravens,_Tower_of_London_2016-04-30.jpg)                                                                                                | Colin                          | CC BY-SA 4.0                |
| `rome-trevi-fountain.svg`       | rome-q06       | CC0 1.0         | [Fontaine Trevi - Rome.jpg](https://commons.wikimedia.org/wiki/File:Fontaine_Trevi_-_Rome.jpg)                                                                                                                                                                | Wilfredo Rodríguez (Wilfredor) | CC0                         |
| `rome-cats.svg`                 | rome-q07       | CC BY-SA 4.0    | [Sacred area in Largo di Torre Argentina 06.jpg](https://commons.wikimedia.org/wiki/File:Sacred_area_in_Largo_di_Torre_Argentina_06.jpg) + [Largo di Torre Argentina cat 11.jpg](https://commons.wikimedia.org/wiki/File:Largo_di_Torre_Argentina_cat_11.jpg) | John Samuel and Wknight94      | CC BY-SA 4.0 / CC BY-SA 3.0 |
| `rome-maritozzo.svg`            | rome-q09       | CC BY-SA 4.0    | [マリトッツォ.jpg](https://commons.wikimedia.org/wiki/File:%E3%83%9E%E3%83%AA%E3%83%88%E3%83%83%E3%83%84%E3%82%A9.jpg)                                                                                                                                        | ノボホショコロトソ             | CC BY-SA 4.0                |
| `new-york-peregrine-falcon.svg` | new-york-q05   | CC BY-SA 4.0    | [Falco peregrinus -perching on building-8.jpg](https://commons.wikimedia.org/wiki/File:Falco_peregrinus_-perching_on_building-8.jpg)                                                                                                                          | slagheap from Canada           | CC BY 2.0                   |
| `new-york-cheesecake.svg`       | new-york-q10   | CC BY-SA 4.0    | [New York Cheesecake - 12387181333.jpg](https://commons.wikimedia.org/wiki/File:New_York_Cheesecake_-_12387181333.jpg)                                                                                                                                        | Thriving Vegetarian            | CC BY 2.0                   |
| `new-york-central-park.svg`     | new-york-q15   | CC BY-SA 4.0    | [Bow Bridge with the Central Park South skyline, Central Park, Manhattan, New York.jpg](https://commons.wikimedia.org/wiki/File:Bow_Bridge_with_the_Central_Park_South_skyline,_Central_Park,_Manhattan,_New_York.jpg)                                        | Christian David                | CC BY-SA 4.0                |
| `istanbul-street-cat.svg`       | istanbul-q06   | CC BY-SA 4.0    | [Cat near Kabataş in Istanbul, 20260605 1734 1298.jpg](https://commons.wikimedia.org/wiki/File:Cat_near_Kabata%C5%9F_in_Istanbul,_20260605_1734_1298.jpg)                                                                                                     | Jakub Hałun                    | CC BY 4.0                   |
| `istanbul-blue-mosque.svg`      | istanbul-q07   | CC BY-SA 4.0    | [Sultan Ahmed Mosque 2022 5.jpg](https://commons.wikimedia.org/wiki/File:Sultan_Ahmed_Mosque_2022_5.jpg)                                                                                                                                                      | kallerna                       | CC BY-SA 4.0                |
| `istanbul-simit.svg`            | istanbul-q09   | CC BY-SA 4.0    | [Simit-2x.JPG](https://commons.wikimedia.org/wiki/File:Simit-2x.JPG)                                                                                                                                                                                          | Barbarossa                     | CC BY-SA 3.0                |
| `sydney-bondi-beach.svg`        | sydney-q06     | CC BY-SA 4.0    | [(1)Bondi Beach 011.jpg](<https://commons.wikimedia.org/wiki/File:(1)Bondi_Beach_011.jpg>)                                                                                                                                                                    | Sardaka                        | CC BY-SA 4.0                |
| `sydney-pavlova.svg`            | sydney-q07     | CC BY-SA 4.0    | [Pavlova garnished with cream and strawberries.jpg](https://commons.wikimedia.org/wiki/File:Pavlova_garnished_with_cream_and_strawberries.jpg)                                                                                                                | brett jordan                   | CC BY 2.0                   |
| `sydney-humpback-whale.svg`     | sydney-q14     | CC0 1.0         | [Humpback Whale underwater shot.jpg](https://commons.wikimedia.org/wiki/File:Humpback_Whale_underwater_shot.jpg)                                                                                                                                              | NOAA Photo Library             | Public domain               |

The land shapes on the Map (`src/ui/map/land.ts`) come from [Natural Earth](https://www.naturalearthdata.com/) (release v5.1.2: `ne_110m_land` for the world map, `ne_50m_land` for the Europe inset), which is in the **public domain**. Made with Natural Earth. The file is generated by [`tools/map/build-land.mjs`](tools/map/build-land.mjs) (Node, no dependencies). It downloads the two GeoJSON files to a folder outside the repository, projects, simplifies and clips them, and writes `land.ts`. To regenerate it, run this from the project root and then `npm test`:

```sh
node tools/map/build-land.mjs [download-dir]
```

The destination and sight facts were drafted by one AI agent, fact-checked by a second AI agent with web sources (NFR-8), and then go through Christian's final check in the pull request. The fact-check report is in [`.docs/content-review/story-2-2-fact-check.md`](.docs/content-review/story-2-2-fact-check.md).

### Playtest build

The human playtest (Story 4.4) runs on a frozen commit of `main`, served from a laptop to the players' phones on the same network:

```sh
npm ci && npm run build && npm run preview -- --host --port 4173 --strictPort
```

The phones open `http://<laptop-ip>:4173`. The plan, the counting rules, the wording to read aloud (English and Norwegian) and the report template are in [`.docs/test-report/playtest-plan.md`](.docs/test-report/playtest-plan.md) and [`playtest-report.md`](.docs/test-report/playtest-report.md).

**Optional: the playtest build (Story 4.6).** `npm run build:playtest && npm run preview:playtest` serves a build on port 4174 that records each journey (routes, transport, money, days; not the name) and sends it to the laptop, where it is saved outside the repository. `npm run playtest:report` prints the report rows from the saved records, and `npm run test:e2e:playtest` tests the build. The paper protocol in the plan is what counts; the build is support. **The digital playtest** (Story 4.6 part 2) adds the consent and the questions on the phone, and the observation sheet on the laptop at `http://localhost:4174/__playtest/sheet?k=<token>` (the address is printed when the preview starts; it answers only the laptop itself).

### How we work (AI and review)

The game is built with Claude Code under the team's control, following the BMAD method:

1. Planning documents first: [product brief](.docs/planning-artifacts/briefs/brief-worldbound-nomad-2026-09-15/brief.md), [PRD](.docs/planning-artifacts/prds/prd-worldbound-nomad-2026-10-12/prd.md), [UX](.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md), [architecture](.docs/planning-artifacts/architecture/architecture-worldbound-nomad-2026-11-13/ARCHITECTURE-SPINE.md) and [epics](.docs/planning-artifacts/epics.md).
2. One story at a time: a spec in [`.docs/implementation-artifacts/`](.docs/implementation-artifacts/) (decisions, acceptance criteria, test evidence), then one branch and one pull request.
3. Every pull request is reviewed by the other team member before merge, and CI must be green. Review comments, found defects and the fixes are in the pull requests on GitHub.
4. Every AI session is logged in [`.logs/`](.logs/) (one folder per member): the task, the plan, what the AI did, the human decisions and the tests. Open points become GitHub issues.
5. The rules for working with Claude Code in this repository are in [`CLAUDE.md`](CLAUDE.md).

### Documentation

- [Product requirements (PRD)](.docs/planning-artifacts/prds/prd-worldbound-nomad-2026-10-12/prd.md)
- [Architecture spine](.docs/planning-artifacts/architecture/architecture-worldbound-nomad-2026-11-13/ARCHITECTURE-SPINE.md)
- [Epics and stories](.docs/planning-artifacts/epics.md)
- [Sprint plan](.docs/implementation-artifacts/sprint-plan.md)
- [UX: experience](.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md) and [design](.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md)
- [Sprint status](.docs/implementation-artifacts/sprint-status.yaml) and story specs in [`.docs/implementation-artifacts/`](.docs/implementation-artifacts/)
- [FR test map](.docs/test-report/fr-test-map.md) (every rule consequence → its test)
- [Accessibility report](.docs/test-report/accessibility-report.md), [playtest plan](.docs/test-report/playtest-plan.md) and [playtest report](.docs/test-report/playtest-report.md)
- [Release readiness](.docs/implementation-artifacts/release-readiness.md) (current state, known limitations, steps to submission)
- [Session logs](.logs/) (one folder per team member)
- [Assessment guide](.docs/reference/sensorveiledning-ibe160-del1.pdf) (course material)
- External reference, **not about this project**: [`architecture/technology.md`](.docs/planning-artifacts/architecture/technology.md) holds notes on another website's stack (Pytagoras Forlag), kept only as background for the technology choice.
