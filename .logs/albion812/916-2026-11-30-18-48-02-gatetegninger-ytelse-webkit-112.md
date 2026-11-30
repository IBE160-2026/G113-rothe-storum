# Gatetegninger: ytelse i WebKit (#112), og merge av #114

## 2026-11-30 kl. 18:48 — Albion812

### Oppgave
Christian ba Claude finne ut hvorfor e2e-testen på #112 var rød, og så å rette det (alternativ 1: gjøre SVG-ene lettere). Etter Thomas' review og godkjenning av #114 ba Christian om å merge #114 og pushe rettelsen til #112, og deretter om å poste en kommentar på #112. Underveis lagde Claude også en prioritert oversikt over hva Thomas måtte gjøre, men den ble ikke postet.

### Plan
- Diagnose fra loggene i CI og trace-filen: hvilke steg som er trege.
- Gjenskape problemet lokalt. Mac-WebKit med skjermkort viste det ikke. Christian valgte Docker med Playwright-bildet for Linux (v1.65.1).
- Finne årsaken med varianter: tomme tegninger, tegninger uten indre masker og `will-change` på tegningslaget.
- Rette det i generatoren, ikke i SVG-filene: `flat_svg()` i `tools/street-drawings/streetlib.py`.
- Sjekke at bildet er det samme, at testene og lint er ok, og at CI er grønn.

### Resultat
- **Diagnose:** UJ-1 på WebKit gikk over 60 s på `af68219`, og samme kildekode besto med 52,5 s på `d2ee25d`. Endringen mellom dem gjaldt bare Python-verktøyet. Trace-filen viste at ankomstkortene var trege: København 26,7 s, Paris 9,1 s og London over 7,5 s. Det andre forsøket, startet av Albion812, feilet på samme sted.
- **Årsak, målt i Docker:** `lib.D.svg()` legger maskene inni hverandre, opptil 83 nivåer dypt (Istanbul). Uten indre masker tok UJ-1 15,1 s, nesten som med tomme tegninger (14,7 s), mot 59,6 s før. `will-change` ga 50,8 s og hjalp altså ikke.
  - **Forkastet første versjon:** de flate maskene gjentok hindringene i hver maske, og København ble 3,6 MB.
  - **Endelig versjon:** hver hindring er definert én gang i `<defs>` og hentes med `<use href="#o…">`. Filene ble 5–27 % større.
- **Samme bilde:** pikselsammenligning i WebKit og Chromium i 2x viser at høyst 0,6 % av pikslene er endret, og bare i kantutjevning. Det verste tilfellet ble forstørret og sett på. Generatoren gir like filer hver gang.
- **NFR-7-testen** (`tests/content/content.test.ts`): `<use>` er tillatt bare inni masker og bare mot `#o<nr>`, og hindringene kan bare være svarte. Testen fanget alle tre feilene som ble lagt inn med vilje.
- **Commit `7b2d70a`** er pushet til `gh-106-street-drawings` (#112). Lint og Prettier er ok, og vitest består 555/555.
  - **CI** (run 46476520683) er grønn: check, og e2e 48/48.
  - **WebKit:** UJ-1 tok 27,7 s, UJ-2 7,7 s og 30-dagersgrensen 7,5 s. Det er under grensen Thomas satte på 30 s, men over målet hans på 15–20 s.
- **Kommentar på #112** er postet etter Christians ja: https://github.com/IBE160-2026/G113-rothe-storum/pull/112#issuecomment-7286861244
- **#114 er merget** med merge-commit `9b67279` på `3c828be`, som Thomas hadde godkjent. CI var grønn, og D1 var bekreftet i #115. Grenene `story-3-2-call-home` og `fix-114-cant-continue-200` er ikke slettet.
- **Lokale endringer:**
  - Playwright-WebKit er installert i `~/Library/Caches/ms-playwright/webkit-2388`.
  - Docker Desktop er startet, og bildet `mcr.microsoft.com/playwright:v1.65.1-noble` er lastet ned.
  - Måleskript og bilder ligger i `/private/tmp/claude-501/svgbench`. De er ikke en del av repoet.
- **Oversikten til Thomas** ble laget i chatten, men ikke postet. Thomas laget sin egen samlede overlevering på #114 kl. 18:27.

### Åpne punkter
- **#112:** Thomas må gå gjennom PR-en igjen og ta stilling til om UJ-1 på 27,7 s er godt nok. Ellers må linjene klippes geometrisk. Han tar også stilling til at tegningene viser kjente landemerker. Det er sporet i PR-en.
- **#124:** `main` må merges inn etter #114, og konfliktene i `App.tsx`, `MapScreen.tsx` og `fr-test-map.md` må løses slik Thomas beskrev på #114. Det er sporet i PR-en.
- **`sprint-status.yaml`:** 3.2 kan settes til `done` på `main` nå som #114 er merget, slik prosessen i #104 sier. Det er ikke gjort, og Christian har ikke bedt om det.
- **#131:** Thomas foreslo spørsmål 4 i fortid, «Hvor gjerne ville du spilt igjen?». Den norske PDF-en må lages på nytt hvis det tas inn.

## 2026-11-30 kl. 18:52 — Albion812

### Oppgave
Christian ba Claude pushe loggen, merge `main` inn i #124 nå som #114 er merget, og lukke prosesser på Mac-en som ikke trengs lenger.

### Plan
- Sjekke hvilke commits som ikke var pushet, og pushe loggen (`f58aba2`).
- Merge `origin/main` inn i `story-2-5-passport-album` i den eksisterende worktreen `../Worldbound-2-5`, som var ren og hadde samme commit som på GitHub. Konfliktene løses etter del 2 i Thomas' integrasjonsoverlevering på #114.
- Kjøre hele kontrollen lokalt før push.

### Resultat
- **Loggen er pushet.** Den eneste commiten som ikke var pushet, var `f58aba2`.
- **#124:** merge-commit `d30fd84` er pushet. Det var konflikter i tre filer:
  - **`App.tsx`:** `case "passport"` er sammen med map og cityDay under 3.2-reglene. Kartet får både propsene for Passport og for Call home, og deretter Can't-continue-arket.
  - **`MapScreen.tsx`:** begge sider beholdes.
  - **`fr-test-map.md`, «Flagged»:** Claudes første løsning beholdt FR-12 og FR-22. De var allerede dekket av 3.2 og 2.5, så Claude rettet det før commit. Nå står bare FR-9 igjen, med ordlyden fra `main`.
- **Kjørt lokalt:** `tsc -b`, eslint og Prettier er ok. Vitest består 590/590, `EXPECTED_ROWS` inkludert, build er ok, og e2e består 51/51 med WebKit.
- **Prosesser:**
  - Docker Desktop er avsluttet. Ingen containere kjørte.
  - Playwright-test-serveren tilhører VS Code-utvidelsen, og `caffeinate` er Christians egen. Begge er latt være.
  - De midlertidige målefilene i `/private/tmp/claude-501` er slettet.
  - Docker-bildet og Playwright-WebKit ligger fortsatt på disken.

### Åpne punkter
- #124 venter på grønn CI og på at Thomas godkjenner merge-commiten, slik han varslet på #114.

## 2026-11-30 kl. 18:56 — Albion812

### Oppgave
Christian ba Claude sette 3.2 til `done` i `sprint-status.yaml` og bytte spørsmål 4 i #131 til fortid, slik Thomas foreslo. Den norske PDF-en skulle også lages på nytt.

### Plan
- Endre `sprint-status.yaml` på `main` etter merge, i en egen docs-commit (prosjektregelen i #104).
- Rette spørsmål 4 i worktreen `.claude/worktrees/story-4-4-norsk` (#131) og pushe.
- Oppdatere HTML-kilden i `~/Documents/Worldbound-playtest/` og lage PDF-en på nytt.

### Resultat
- **`b086979` på `main`:** `3-2-call-home-and-can-t-continue-sheets-ui` er satt til `done`, og `epic-3` også. Alle tre stories i Epic 3 er ferdige, og statusdefinisjonene i fila sier da at eposet er ferdig. Retrospektiven er fortsatt valgfri, og `last_updated` er oppdatert.
- **`ad8156f` på #131:** spørsmål 4 er nå «Hvor gjerne ville du spilt igjen?» i `playtest-plan.md`, i fortid som den engelske kilden.
- **`observasjonsskjema-no.pdf`** er laget på nytt med den nye ordlyden i alle fem skjemaene. Claude sjekket side 2 visuelt.

### Åpne punkter
- #131: Thomas må godkjenne PR-en på nytt hvis den nye commiten opphevet godkjenningen hans. Status da loggen ble skrevet: se GitHub.

## 2026-11-30 kl. 19:00 — Albion812

### Oppgave
Christian ba Claude merge PR-ene som var godkjent.

### Plan
- Sjekke hver PR før merge: godkjenning, CI, konflikter mot `main` (`git merge-tree`) og om andre PR-er bygger på grenen.
- Merge med merge-commit og `--match-head-commit`, og la grenene stå.

### Resultat
- **Merget** (godkjent av Thomas, grønn CI, ingen konflikter):
  - #128 → `6550a43`
  - #129 → `5b381b2`
  - #130 → `84cf0ca`
  - #131 → `3d7602e`
- **#131:** Thomas godkjente `402d9b5`. Den siste commiten, `ad8156f`, er spørsmål 4 i fortid, som var hans eget forslag. CI ventet til den var grønn før merge.
- **Lukket automatisk** gjennom «Closes» i PR-beskrivelsene:
  - #88 (#128)
  - #86 og #46 (#129)
  - #6, #7 og #8 (#130). For #7 er OQ7 utsatt etter beslutning, og retningen i addendum §5 gjelder inntil videre.
- **`sprint-status.yaml`** er ikke endret, siden ingen story ble ferdig med disse PR-ene. 4.4 er fortsatt `in-progress`.

### Åpne punkter
- #124 og #112 venter på Thomas. Det er sporet i PR-ene.

## 2026-11-30 kl. 19:07 — Albion812

### Oppgave
Christian ba Claude reviewe Thomas' to nye PR-er: #133 (#117, opplest tekst med 1 dag igjen) og #132 (EC5, Esc etter klikk i menyen og rute-arket, og kanten i mørk modus). Reviewene skulle postes etter godkjenning.

### Plan
- Lese diff og beskrivelse, og sjekke konflikter mot `main` (og mot #124 for #132).
- Kjøre tsc, eslint, Prettier og vitest på hodet av PR-en. For #132 også på `main` med #132 merget inn, siden grenen var laget før #114.
- Mutasjonstest: fjerne rettelsen og se at den nye testen feiler.
- For #132: lete etter andre dialoger med samme feil, og prøve dem med en midlertidig e2e-test som ikke er committet.

### Resultat
- **#133:** APPROVE er postet på `136a9cb`.
  - Logikken er riktig for 2 eller flere, 1 og 0 dager igjen.
  - tsc, eslint og Prettier er ok, og vitest består 564/564. Den nye testen feiler uten rettelsen.
  - Merknad som ikke blokkerer: `spec-3-2` (linje 112) beskriver `barLabelNone`, men ikke `barLabelOne`.
- **#132:** kommentar-review er postet på `5f1fda1`: https://github.com/IBE160-2026/G113-rothe-storum/pull/132#pullrequestreview-6117736153
  - **I orden:** `tabIndex={-1}` på menyen og de to visningene av rute-arket, og kanten i mørk modus. `sheet-focus.spec.ts` består 4/4 i Chromium og WebKit, og menytesten feiler uten `tabIndex`.
  - **Funn:** etter merge med `main` har `RouteSheet.tsx` en tredje dialog, Call home-visningen fra #114 (D1), uten `tabIndex`. Den midlertidige testen viste at fokuset havner på BODY etter et klikk på vanlig tekst, og at Esc da ikke lukker arket. Kontrollen uten klikk lukket arket.
  - **Samme feil i `CallHomeSheet`** (3.2), prøvd på samme måte. `ArrivalSheet` og `CantContinueSheet` mangler også `tabIndex`, men de er ikke prøvd.
  - Christian godkjenner når Call home-visningen i rute-arket er med.

### Åpne punkter
- #132: Thomas legger til `tabIndex` i Call home-visningen i rute-arket, og tar eventuelt med de andre arkene. Det er sporet i reviewen.
- #133: klar til merge.

## 2026-11-30 kl. 19:09 — Albion812

### Oppgave
Christian ba Claude merge #133.

### Plan
- Sjekke godkjenning, CI, konflikter mot `main` og om andre PR-er bygger på grenen. Deretter merge med merge-commit og `--match-head-commit`.

### Resultat
- **#133** er merget som `34cb924` på `136a9cb`. Christian hadde godkjent den, CI var grønn, og det var ingen konflikter.
- **#117** ble lukket automatisk av «Closes #117».
- Grenen `fix-117-one-day-label` er ikke slettet.

### Åpne punkter
Ingen nye.

## 2026-11-30 kl. 19:11 — Albion812

### Oppgave
Christian ba Claude merge #124 (Story 2.5, Passport og album) etter at Thomas hadde godkjent `d30fd84` kl. 19:08.

### Plan
- Sjekke godkjenning, CI, konflikter og om andre PR-er bygger på grenen.
- Siden `d30fd84` hadde `main` fått kode fra #128 og #133. Derfor ble `main` og #124 merget på prøve i en midlertidig worktree, og tsc, eslint og vitest ble kjørt på resultatet før merge.

### Resultat
- **Prøvemergen** hadde ingen konflikter. `tsc -b` og eslint var ok, og vitest besto 591/591.
- **#124** er merget som `c2b11db`. #79 og #123 ble lukket automatisk av «Closes».
- Grenen `story-2-5-passport-album` og worktreen `../Worldbound-2-5` er ikke slettet.

### Åpne punkter
- `sprint-status.yaml`: 2.5 kan settes til `done` på `main` (#104). Epic 2 er ikke ferdig, fordi 2.3 venter på #112.
- #120 og #121: Thomas har bekreftet beslutningene, men issuene er fortsatt åpne. Christian må godkjenne at de lukkes.

## 2026-11-30 kl. 19:12 — Albion812

### Oppgave
Christian godkjente to ting: å sette 2.5 til `done` i `sprint-status.yaml`, og å lukke #120 og #121.

### Plan
- Gjøre endringen i sprint-status på `main` i en egen docs-commit (#104).
- Lukke issuene med en kommentar som viser til Thomas' bekreftede beslutning og til #124.

### Resultat
- **`66c502b`:** 2.5 er satt til `done`, og `last_updated` er oppdatert. Epic 2 står fortsatt som `in-progress`, fordi 2.3 venter på #112.
- **#120 og #121** er lukket med kommentar.

### Åpne punkter
Ingen nye.

## 2026-11-30 kl. 19:24 — Albion812

### Oppgave
Christian ba Claude merge `main` inn i #112. Thomas hadde reviewet ytelsesrettelsen på nytt kl. 19:13: regresjonen i WebKit var løst, og ingen funn blokkerte. Han ba om at `main` ble merget inn, slik at CI kjører på nytt.

### Plan
- Bruke worktreen `../Worldbound-gh-106`. Den var ren, men én commit bak, så den ble først spolt frem til `7b2d70a`.
- Merge `origin/main` inn, gi merge-commiten en tydelig melding og kjøre hele kontrollen før push.

### Resultat
- **Merge-commit `e5a2539`** er pushet uten konflikter.
- **Lokalt:** `tsc -b`, eslint og Prettier er ok. Vitest består 602/602, build er ok, og e2e består 51/51 med WebKit.
- **CI på `main`** er grønn på `ed5818f`, som tester alt som ble merget i kveld (#114, #124, #128–#131 og #133). De tidligere kjøringene på `main` ble avbrutt av nyere pusher.

### Åpne punkter
- **#112:** venter på den formelle godkjenningen fra Thomas og på hans UX-beslutning om landemerkene. Det er sporet i PR-en.
- **Forslag fra Thomas:** `callHome.test.ts` («query and apply agree») fikk tidsavbrudd under last. Han foreslår en tidsgrense på 30 000, som i #88. Det er ikke laget noe issue, fordi Christian ikke har bedt om det.

## 2026-11-30 kl. 19:29 — Albion812

### Oppgave
Christian ba Claude reviewe #132 på nytt etter Thomas' rettelse (`c8c8597`) og poste reviewen. Underveis kom CI-resultatet for #112 etter at `main` var merget inn.

### Plan
- Se på det PR-en selv endrer sammenlignet med `main`, og sjekke at alle dialogene i `src` er dekket.
- Kjøre tsc, eslint, Prettier og vitest, og `sheet-focus.spec.ts` i Chromium og WebKit.
- Mutasjonstest: fjerne linjen i ett ark om gangen og se at riktig test feiler.

### Resultat
- **#112:** CI er grønn på `e5a2539`, med e2e 51/51. UJ-1 i WebKit tok 15,7 s, mot 27,7 s i forrige kjøring.
- **#132:** APPROVE er postet på `c8c8597`.
  - Alle åtte dialogene har `tabIndex={-1}`.
  - `sheet-focus.spec.ts` består 8/8 i Chromium og WebKit.
  - Uten linjen i `CantContinueSheet`, `ArrivalSheet` eller `CallHomeSheet` feiler akkurat én test.
  - tsc, eslint og Prettier er ok, og vitest består 591/591. Det er ingen konflikter mot `main`.

### Åpne punkter
- #132 er klar til merge.
- #112 venter på den formelle godkjenningen fra Thomas og på UX-beslutningen hans om landemerkene. Det er sporet i PR-en.

## 2026-11-30 kl. 19:30 — Albion812

### Oppgave
Christian ba Claude merge #132.

### Plan
- Sjekke godkjenning, CI, konflikter og om andre PR-er bygger på grenen. Deretter merge med merge-commit og `--match-head-commit`.

### Resultat
- **#132** er merget som `3661fba` på `c8c8597`. Christian hadde godkjent den, CI var grønn, og det var ingen konflikter.
- Grenen `fix-a11y-sheet-focus` er ikke slettet.

### Åpne punkter
Ingen nye.

## 2026-11-30 kl. 19:36 — Albion812

### Oppgave
Christian spurte hvor langt unna dere er. Etter statusgjennomgangen godkjente han å sette Epic 1 til `done` og lukke #115.

### Plan
- Status ut fra `sprint-status.yaml`, åpne issues og `sprint-plan.md`. Kodefrysen er 13.12, og innleveringen er 15.12.
- Gjøre endringen i sprint-status på `main` i en egen docs-commit (#104), og lukke #115 med en kommentar.

### Resultat
- **Statusen** ble gitt i chatten. Det som gjenstår i kjernen:
  - playtesten 4.4, 3.–5.12;
  - #112, som gjør 2.3 og Epic 2 ferdig;
  - at Thomas bekrefter status for 4.2 og 4.3;
  - 4.5 (#102);
  - refleksjonsrapporten (#126).
- **`26ae040`:** `epic-1` er satt til `done`. Alle storiene 1.1–1.7 var allerede `done`.
- **#115** er lukket med en kommentar om at D1 er bekreftet av Thomas og er på `main` med #114.

### Åpne punkter
Ingen nye.

## 2026-11-30 kl. 19:39 — Albion812

### Oppgave
Christian spurte hva som må krysses av i rapporten før testøkten, og ba Claude krysse av for ham.

### Plan
- To linjer i `playtest-report.md` (tellereglene og den norske ordlyden) har én boks per person. Christian krysser bare av sine egne.
- Endringen gjøres på en egen gren med PR, siden 4.4 er delt, og Thomas legges til som reviewer.

### Resultat
- **PR #134** (`story-4-4-confirm-christian`): Christians to bokser er krysset av (☑). Tellereglene ble bekreftet på #109 (29.11), og den norske ordlyden kommer fra #131. Thomas' bokser er tomme, og han er bedt om å krysse av sine.
- **Worktreen** for #131 (`.claude/worktrees/story-4-4-norsk`) er fjernet, siden PR-en er merget.

### Åpne punkter
- **#134:** Thomas krysser av sine to bokser og godkjenner. Det er sporet i PR-en.

## 2026-11-30 kl. 20:03 — Albion812

### Oppgave
Christian ba Claude merge #112 etter at Thomas hadde godkjent `e5a2539` og tatt UX-beslutningen om landemerkene på #106.

### Plan
- Sjekke godkjenning, CI, konflikter og om andre PR-er bygger på grenen.
- `main` hadde fått #132 (`tabIndex` på ankomstkortet) etter godkjenningen. Derfor ble `main` og #112 merget på prøve, og testene ble kjørt før merge.

### Resultat
- **Prøvemergen:** ingen konflikter. `tsc -b` og eslint var ok, vitest besto 602/602, og e2e besto 59/59 med WebKit.
- **#112** er merget som `549bc3a`. #106 ble lukket automatisk av «Closes».

### Åpne punkter
- **Story 2.3:** Thomas leder storyen og bekrefter at den er ferdig. Etter det kan 2.3 og Epic 2 settes til `done` i `sprint-status.yaml`.
- **#113**, gatetegninger etter referansefoto, er fortsatt åpen. Tegningene ble laget på nytt i #112, så issuet kan trolig lukkes. Christian må godkjenne det.

## 2026-11-30 kl. 20:19 — Albion812

### Oppgave
Christian bestemte at 2.3 og Epic 2 skal settes til `done` nå, uten å vente på at Thomas bekrefter 2.3 separat. Han godkjente også å lukke #113.

### Plan
- Gjøre endringen i sprint-status på `main` i en egen docs-commit (#104).
- Lukke #113 med en kommentar som viser til #112 og til krediteringen.

### Resultat
- **`4de253a`:** `2-3-arrival-fact-card-ui` og `epic-2` er satt til `done`. Commit-meldingen sier at dette er Christians beslutning, tatt før Thomas har bekreftet 2.3 separat.
- **#113** er lukket med en kommentar. Gatetegningene er laget på nytt etter referansefoto og er på `main` med #112. Krediteringen står i `content/destinations.json` og `public/assets/streets/README.md`, som begge ble sjekket.

### Åpne punkter
Ingen nye.

## 2026-11-30 kl. 20:23 — Albion812

### Oppgave
Christian spurte om alt var pushet før han kjører `/clear`, og ba Claude rydde worktrees.

### Plan
- Sjekke grener som ikke er pushet, og worktrees med endringer som ikke er committet.
- For hver worktree: er PR-en merget, er grenen med i `main`, finnes det endringer som ikke er committet, og bruker en prosess den (`lsof`)?

### Resultat
- **Alt fra økten var pushet.** Den eneste lokale grenen uten kopi på GitHub er `worktree-pr-124-merge` med `bf0f753`, fra en annen økt. Arbeidet er allerede på `main` gjennom #124.
- **Fjernet 11 worktrees.** Alle hadde merget PR, grenen var med i `main`, og de var rene og ikke i bruk:
  - `../Worldbound-2-5`, `-3-2`, `-gh-106`, `-gh-11`, `-gh-6-7-8`, `-gh-86-46`, `-gh-88`, `-gh-92`, `-polaroid` og `-stamp`;
  - `.claude/worktrees/gh-104-sprint-status-on-main`.
  - Grenene er ikke slettet.
- **Beholdt:**
  - `reflection-report`, fordi #126 er åpen.
  - `pr-124-merge`, fordi commiten bare finnes lokalt.

### Åpne punkter
- ~~Om `worktree-pr-124-merge` (`bf0f753`) skal slettes, må Christian bestemme.~~ Christian sa ja, og både worktreen og den lokale grenen er slettet. Arbeidet er allerede på `main` gjennom #124.

## 2026-11-30 kl. 20:30 — Albion812

### Oppgave
Christian ba Claude fjerne Docker-bildet og Playwright-WebKit som lå igjen på disken etter feilsøkingen av #112.

### Plan
- Sjekke først at prosjektet ikke trenger dem lokalt. WebKit kjører lokalt bare med `PW_WEBKIT=1` (`playwright.config.ts:13`), og CI laster ned sin egen. Worldbound har ingen Dockerfile eller compose-fil.
- Slette `webkit-2388`, starte Docker Desktop, se på bildene og slette bare Playwright-bildet. Christian godkjente planen.

### Resultat
- **Playwright-WebKit:** `~/Library/Caches/ms-playwright/webkit-2388` (319 MB) er slettet. Chromium, headless shell og ffmpeg er beholdt, siden lokale tester bruker Chromium.
- **Docker:** `mcr.microsoft.com/playwright:v1.65.1-noble` (3,63 GB) er slettet med `docker rmi`. `hello-world` og to avsluttede containere fra to måneder siden er latt være. Docker Desktop er avsluttet igjen.
- Docker-datamappen gikk fra 3,6 GB til 2,2 GB. `Docker.raw` krymper ikke mer av seg selv.
- Ingen endringer i repoet.

### Åpne punkter
Ingen.
