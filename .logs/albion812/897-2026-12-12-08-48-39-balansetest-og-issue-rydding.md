# Balansetest (#148), issue-rydding og severdighetsfakta (#172)

## 2026-12-12 kl. 08:48 — Albion812

### Oppgave
Finne en løsning som gjør topptittelen «Worldbound» mulig å nå, siden balansesøket viste at 8 stempler er umulig med €24 per riktig svar (#148). Deretter lage balansetesten, forberede søndag, rydde i åpne issues og rette upresise severdighetsfakta (#172).

### Plan
- `bmad-advanced-elicitation` med fem metoder (reframe, morphological analysis, subtraction, map vs territory, cascading failure) på valget mellom A (behold), B (€25), D (Worldbound ved 7) og E (maks 7 stempler som regel).
- Skrive specen om fra B til D, spørre Thomas om ja/nei på #148 før koden for titlene, og lage balansetesten nå fordi den trengs både ved A og D.
- Spec: `.docs/implementation-artifacts/spec-gh-148-balance-test-with-work.md` (gren `gh-148-balance-work`).
- Sortere de 22 åpne issuene mot `main` `6dfcdba`; lukke bare det Christian godkjenner.
- #172: sjekke de fire faktaene mot kildene på nytt (web-fetch-agent) og rette bare de som er omstridt.

### Resultat
- **Valg: D.** Elicitation viste at E gir samme utfall som D (økonomien stopper allerede på 7), men med ny regel og kode; B gir én rute med null feil og €15 margin (mot SM-C2). Beste 7-stempelsreise kommer hjem med €850, altså plass til omtrent 35 feil svar. Christian godkjente D.
- **Spec** skrevet om til D og pushet (`8944974`): `config.worldboundStamps` (7, valgfri med fallback til antall byer), 5 Tourist / 6 Globetrotter / 7–8 Worldbound, betaling uendret €24. P2 og P3 fra første elicitation faller bort.
- **Kommentar til Thomas** på #148 med ja/nei-spørsmålet: https://github.com/IBE160-2026/G113-rothe-storum/issues/148#issuecomment-7647272424
- **Balansetest** (`39edc48`, pushet): Work-caset med TEST-spørsmål i fire byer er erstattet med fire case på ekte innhold: alle byer har spørsmål, Work beholder alle mål-sett, 7 stempler når målet (også med fullt album), 8 kommer aldri hjem. Kommentaren om søket sier nå at det gir det sanne maksimum. Kjørt: `tests/balance` 8/8, `npm test` 890/890, lint og `tsc -b` grønne. Mutasjonssjekk: med `payPerCorrect` 25 feiler bare 8-caset (første versjon lot også 7-caset feile; rettet til `toContain(7)`). E2e og playtest-e2e ikke kjørt ennå.
- **Issues:** lukket etter Christians godkjenning, med kommentar: #9, #157, #158, #171 (løst) og #52 (not planned, Thomas 30.11). 17 åpne igjen.
- **#172:** to fakta rettet i `content/sights.json` (Colosseum «opened by Emperor Titus in AD 80», Empire State Building «about 13 and a half months»), notert i gjennomgangstabellene for Roma og New York. Topkapı og Harbour Bridge beholdt med begrunnelse. Kjørt: lint, `tsc -b`, `npm test` 887/887. PR #186 med Thomas som reviewer, `Closes #172`.
- Samlet melding til Thomas (sju saker) lagt på utklippstavlen for Christian.

### Åpne punkter
- Thomas svarer ja/nei på D i #148; deretter titler, config og dokumentasjon (eller bare test og funnet ved nei), e2e og playtest, PR (#148).
- Reviews som må godkjennes i kveld: #184, #183, #182, #170, #185 og #186 (#172).
- Søndag: dokumentasjons-PR med README-status og ny `release-readiness.md`, rettelser i #163 og #125.
- Kjente begrensninger som blir stående: #166, #151, #118, #119, #165, #180, #175, #149, #144, #145.

## 2026-12-12 kl. 09:16 — Albion812

### Oppgave
Fortsettelse mens vi venter på Thomas: forklare retrospektiven (#185), stikkord til refleksjonsrapporten (3.3 og 4.2), forklare og planlegge README-testen med en person utenfor gruppen (4.5), kjøre e2e på #148-grenen og rette utdatert dokumentasjon.

### Plan
- Stikkord bare som fakta med kilder og spørsmål, etter KI-regelen Christian bekreftet: KI-hjelp er tillatt til det tekniske, men refleksjonen og analysene skal være gruppens egne.
- Kildene til hvert nytt punkt kontrollert mot PR-er, logger og specer før de ble skrevet inn.
- README-testen flyttes til søndag før frysen, så kodefeil kan rettes; malen i spec 4.5.

### Resultat
- **Refleksjonsrapporten** (gren `reflection-report-draft`, PR #126, pushet): `f186650` stikkord i 3.3 (quiz-juksing #143, Call home som kunne vinne #70, race-funnene i #73 testet på ekte iPhone, spec 3.3 D8, UJ-2-testen, absolutte stier, retro X1 og X4, #148 i dag) og 4.2 (nytt avsnitt om styring og ansvar); `8f824c3` varselboksen og 5.2 beskriver KI-regelen. Rapporten har 4 929 ord. UJ-2-punktet er merket for sjekk: retrospektiven sier Christian rettet testen, logg 969 sier bare «jeg rettet».
- **README-testen (4.5):** observasjonsmal i `spec-4-5-readme-runnability-and-repository-check.md` (regler, faktatabell, seks steg med tider, funn og konklusjon), PR #187 med Thomas som reviewer. Forslag: én observerer, den andre retter funn.
- **#148-grenen:** `npm run test:e2e` 64/64 og `npm run test:e2e:playtest` 16/16 på `39edc48`.
- **Dokumentasjon** (PR #188, `Closes #163`, `Closes #125`): `epic-5-context.md` og `epics.md` stemmer med 5.1 og D3; `spec-5-1` og `spec-5-2` satt til `done`, 5.2-oppgavene krysset av etter sjekk mot `main` `a2b72ed`; mappetreet i ARCHITECTURE-SPINE stemmer med `src/`. Lint grønn; prøvemerge mot #182 uten konflikt.
- Tilleggsmelding til Thomas om #187 og README-testen lagt på utklippstavlen for Christian.

### Åpne punkter
- Thomas svarer ja/nei på #148, og ser på #184, #183, #182, #170, #185, #186, #187 og #188.
- Finne en person utenfor gruppen til README-testen søndag formiddag (4.5, #187).
- Retrospektiven (#185) gjøres sammen: Epic 4-status, 4.4 til `done`, `b28db9e`, Thomas sine logger.
- Refleksjonsrapporten: gruppen skriver vurderingene i 3.3 og kapittel 4–7 og 7.4; liste over viktige prompts (linje 86) gjenstår.

## 2026-12-12 kl. 09:26 — Albion812

### Oppgave
Liste over de viktigste promptene til refleksjonsrapporten, en valgfri Android-sjekk i README-testen, og et statusbilde i samme format som fredagens fremdriftsbilde.

### Plan
- En lesende subagent søkte gjennom alle logger og `.memlog.md`-filer etter prompts som styrte prosjektet; de ordrette sitatene ble kontrollert mot kildene før de ble lagt inn.
- Android-sjekken legges etter README-testen, utenfor AC1, for å lukke hullet i #151 (Thomas testet bare Chrome på Mac).

### Resultat
- **Prompt-listen** i refleksjonsrapporten 2.4 (`6cd9bc8`, `reflection-report-draft`, pushet): 12 prompts fra oktober til 10.12, fra både Christian og Thomas, merket «ordrett» eller «referat», med kilde og hva de førte til. Funn: ingen `.memlog.md` har ordrette prompts, og Thomas sine logger har nesten bare referater.
- **Designer-sitatet** «Tenk at dere er designere, arkitekter og turister på tur.» i 4.2 fantes ikke i noen logg eller fil i repoet. Det ble funnet i chat-historikken (Christian, 30.11 kl. 08:04), og kilden står nå som «chat-historikk 30.11, ikke i loggene».
- **Android-sjekk** (dobbel Back, #151) som valgfri seksjon i observasjonsmalen i spec 4.5 (`1aa23ea`, PR #187, pushet).
- **Statusbilde** `fremdrift-2026-12-12-formiddag.svg` på Christians skrivebord, i samme format som fredagens (baner, dagskolonner, NÅ-linje). Ikke i repoet.

### Åpne punkter
- Uendret fra seksjonen kl. 09:16. I tillegg: testpersonen bør helst ha en Android-telefon, så #151 kan lukkes (#187).

## 2026-12-12 kl. 12:55 — Albion812

### Oppgave
Kladd til `release-readiness.md`, review av #170, prøvesammenslåing av alle åpne PR-er, merge av det Thomas godkjente, sprint-status, og implementering av alternativ D på #148 etter Thomas sitt ja.

### Plan
- Kladden lages på en lokal gren og pushes ikke før docs-PR-en søndag.
- Alle åpne PR-er slås sammen lokalt i en midlertidig worktree (`trial-merge-1212`) for å finne konflikter og en trygg rekkefølge før merge.
- D implementeres etter specen `spec-gh-148-balance-test-with-work.md` på `gh-148-balance-work`, etter at grenen har fått inn ny `main`.

### Resultat
- **Kladd `release-readiness.md`** (`7d3f163`, lokal gren `release-readiness-draft`, ikke pushet): status per 12.12, åpne PR-er, de 10 kjente begrensningene, testtall med commit og hvem som kjørte dem, steg til innlevering og tomme tabeller for kvelden og søndag.
- **#170:** påstandene sjekket mot loggene 907 og 909. Review-kommentar postet, deretter godkjent av Christian på `75bc37e` etter at Thomas hadde sjekket den commiten.
- **Prøvesammenslåing** av ni grener på `origin/main`: én konflikt (#184 mot #188 i `ARCHITECTURE-SPINE.md`). Etter `npm ci`: lint, Prettier og `tsc -b` grønt, `npm test` 923/923, e2e 66/66, playtest e2e 16/16. `node_modules` i hovedmappa er utdatert (mangler `@axe-core/playwright`), så `tsc -b` feiler der.
- **Thomas (10:57–11:03):** godkjente #183, #186, #184, #182 og #188; JA til D på #148; kommentar på #185 med fire rettelser og beslutningene Epic 4 `accepted-with-open-items` og 4.4 `done`.
- **Merget:** #183 `ca66189`, #186 `6c99123`, #184 `246dbbd`, #182 `0fd689c`, #170 `35dc13c`, og #188 `6660efc` etter at konflikten ble løst i `bd79139` (mappetreet fra #188 pluss `map/land.ts (generated)`). Lukket automatisk: #167, #172, #160, #122, #163, #125. CI og Pages grønne på `main`.
- **`sprint-status.yaml`** (`af2a187`, pushet): 4.4 `done`. `epic-4` står fortsatt som `in-progress`, fordi `accepted-with-open-items` ikke er en gyldig status i fila; beslutningen føres i retroen (#185).
- **#148 alternativ D** (`203066f`, PR #189 med Thomas som reviewer):
  - `config.worldboundStamps: 7`; zod sjekker at den er over `goalStamps` og ikke over antall destinasjoner; `rankTitle` faller tilbake til alle destinasjoner uten feltet.
  - Tester: 7 → Worldbound (regel og oppsummering), tre innholdstester, og et balansetilfelle for at terskelen 7 kan nås.
  - Dokumenter: PRD (FR-25, Decision U, Revision Log), `fr-test-map.md`, `sprint-plan.md`, `EXPERIENCE.md`, `epic-5-context.md` og specen.
  - Kjørt lokalt: lint, `tsc -b`, `npm test` 930/930, e2e 66/66, playtest e2e 16/16. Mutasjon `worldboundStamps: 8`: nøyaktig de fire 7-stempel-testene feiler. CI grønn på #189.
  - **Feil underveis:** `git checkout -- content/config.json` etter mutasjonssjekken satte config tilbake til versjonen uten `worldboundStamps`. Oppdaget i `git status` før commit; feltet ble lagt inn igjen, og hele suiten ble kjørt på nytt.

### Åpne punkter
- Thomas reviewer #189 i kveld; ellers gjelder alternativ A (#148).
- Retrospektiven (#185): Thomas sine fire rettelser og begge sine egne vurderinger.
- README-testen søndag formiddag (#187), gjerne med en Android-telefon for #151.
- Docs-PR søndag: README-status og `release-readiness.md` (kladd `7d3f163`).
- Rydding søndag: merga grener på GitHub, worktreen `trial-merge-1212`, `npm ci` i hovedmappa.

## 2026-12-12 kl. 14:12 — Albion812

### Oppgave
Thomas sine rettelser i retroen (#185) og Christians bekreftelse av Epic 4, en axe-sjekk og VoiceOver-sjekklister, og å føre inn Christians VoiceOver-tester.

### Plan
- Retro-rettelsene sjekkes mot kildene før de føres inn; bare fakta, ingen vurderinger.
- Forventet opplesning i sjekklistene hentes fra appens tilgjengelighetstre (midlertidige Playwright-skript på `main` `ff44b18`, slettet etterpå), ikke gjettes.
- Christians resultater kopieres ordrett; uklare svar avklares med ham før de føres inn.

### Resultat
- **Retro #185** (`retro-epics-1-5`, pushet): `2f68d47` Thomas sine fire rettelser (#148 målt og D besluttet; Thomas sine logger stopper 7.12 ved `ee723a9`, sjekket mot alle remote-grener; A1 og A2 avgjort; Epic 4-beslutningen og A3/Q1). `c6e5878` Christian bekrefter Epic 4 `accepted-with-open-items`. Thomas hadde selv lagt inn sine egne refleksjoner i `2628d9e`.
- **axe** (Chromium, 375 px, lyst og mørkt, `main` `ff44b18`): `label-content-name-mismatch` (WCAG 2.5.3) på svarknappene og pass-stripen; skiftresultatet uten avvik. Ført som kjent begrensning i **#190** (godkjent av Christian), ikke rettet før frysen.
- **VoiceOver for Work-skjermene (#166):** Christian testet 12.12 kl. 13:30 på iPhone (iOS 27.2.1, Safari, Pages `ff44b18`); alle 14 punktene bestått. Funn: dansk uttale (kjent begrensning). PR **#191** (`b0f1f4d`, `Closes #166`, Thomas som reviewer) med rapporten `voiceover-work-2026-12-12.md` (skjemaet ordrett), spec 5.3 og `accessibility-report.md`.
- **VoiceOver for kjernen (UJ-1):** ført inn i #191 som bestått (`1890c39`), men Christian trakk resultatet tilbake samme dag fordi han hadde fylt ut skjemaet for raskt. Revertert i `2624cb8`, og PR-beskrivelsen er rettet. Nytt skjema med ja/nei per punkt og et eget spørsmål om dobbel opplesning ligger på Christians skrivebord (`voiceover-uj1-sjekkliste-ny.md`).
- Skjermopptakene ligger hos Christian, ikke i repoet.

### Åpne punkter
- VoiceOver-runden for UJ-1 kjøres på nytt av Christian i dag (Story 4.3).
- #118 tastatursjekk på Mac; #151 Android ved README-testen (#187).
- Thomas reviewer #189, #191 og `2f68d47`/`c6e5878` i #185.
- Christians egne vurderinger i retroen (#185).

## 2026-12-12 kl. 22:12 — Albion812

### Oppgave
Ny VoiceOver-runde over UJ-1, tastatursjekken (#118), og README-testen med en person utenfor gruppen (Story 4.5, AC1) over Teams, med Android-sjekken av #151 til slutt. Resultatene skulle føres inn, og README-hullene rettes.

### Plan
- Christians resultater kopieres ordrett. Uklare svar avklares med ham før de føres inn.
- Lagrede reiser (`worldbound.journey` i localStorage) gjør at tastaturtesten når arkene uten å spille fram dit. Begge ble sjekket med skript før de ble gitt til Christian.
- README-testen følger reglene og malen i spec 4.5 (#187). Oppskriften lå på Christians skrivebord (`readme-test-oppskrift-2026-12-12.md`).

### Resultat
- **UJ-1 med VoiceOver (ny runde):** Christian brukte det nye skjemaet med Pages `4d4f494`. Funnet «Day complete leses to ganger» ble rettet i **PR #192** (`1487c3a`): `aria-hidden` på eyebrow-linjen på første dag, og en test som feiler uten rettelsen. Rapporten `voiceover-uj1-2026-12-12.md` med Christians skjema ordrett ligger i `3e47a05`. Det ble lagt en kommentar på #151 om Z-sveipet (7b).
- **Tastatursjekk #118:** Christian testet i Chrome med Pages `5cdd7f2`. Skjemaet er ført inn ordrett i **PR #193** (`Closes #118`).
- **README-testen (Story 4.5, AC1):** kjørt 20.36–21.22 av en person utenfor gruppen, med pseudonymet «Jespenskov Wedowski» etter Christians valg. Testen gikk på Windows 11 med Edge, commit `5cdd7f2`, og stoppeklokka viste 45:38.
  - Forsøk 1 ble stoppet fordi README ikke hadde noe `git clone`-steg. Klone-kommandoene ble gitt i Teams-chatten.
  - Testpersonen trengte hjelp etter Install.
  - Uten spillingen etter første by tok testen ca. 18 min.
  - `npm test` besto (antallet ble ikke notert), og `npm run test:e2e` ga 66.
  - **Christians vurdering: AC1 ikke oppfylt.**
- **PR #187:** `ac9e128` merget main inn, `092888f` la inn skjemaet (`.docs/test-report/readme-run-2026-12-12.md`) og spec 4.5 (AC1 ❌), og `c5a50c5` la til Quick start, Git og en Windows-merknad i README. Kommentar på PR-en. Prettier og lint grønne.
- **Android (#151):** dobbel Back på kartet forlot spillet. Telefonen var en Samsung S25 Ultra med Android 17 og Chrome 158. Kommentar på #151 (issuecomment-7659946207). Issuen står åpen.
- **«Goal not reached» med 5 stempler:** riktig etter reglene. Å ringe hjem avslutter reisen uten mål (`src/rules/end.ts`), og Call home-arket sier det selv. Testpersonen forventet likevel «goal reached».
- **Etter loggen kl. 22:12:**
  - Albumfunnet ble opprettet som **#194** etter Christians ja.
  - Pages-lenken ble lagt øverst i Quick start (`50d9efe`, #187).
  - Fremdriftsmodellen for kvelden ligger på Christians skrivebord (`fremdrift-2026-12-12-kveld.svg`).
- **Beslutning (Christian, 12.12 kveld):** siste merge flyttes fra lørdag kveld (Stop 4) til søndag 13.12 før frysen kl. 17. Christians ord: «Jeg føler vi ligger bra ann. vi har mulighet til å flytte litt på tidsskjemaet. Thomas kan reviewe og merge imorgen.» Beslutningen er ført inn i `sprint-plan.md` (`38c910e`, #187). Thomas har ikke bekreftet den ennå.
- **#194 og #151 (Christian: «ja, gjør A for #194 og før #151 som kjent begrensning»):**
  - **PR #195** med Thomas som reviewer. `83c7f3d`: Passport åpnet fra Day complete viser «‹ Back» i stedet for «‹ Map». Det gjøres med en ny prop `backTo`, og oppførselen er uendret. Commiten inneholder også tester, EXPERIENCE og spec 2.5, og `Closes #194`.
  - `316f3e7`: #151 er ført som kjent begrensning i spec #100 og i kommentaren i `App.tsx`. Kladden til release-readiness er oppdatert lokalt (`e017552`, ikke pushet).
  - Sjekket: lint og tsc rene, 930/930 enhetstester og 66 e2e. Mutasjonssjekk: uten `backTo="dayComplete"` feiler 2 tester.
  - #151 lukkes som «not planned» etter merge.
- **Prøvemerge** av #187, #192, #193 og #195 oppå main (`trial-merge-1212`): ingen konflikter, 930/930 enhetstester, 66 e2e og 16 playtest. En melding til Thomas med rekkefølge og tidsbruk ligger på Christians utklippstavle.
- **Status mot sensorveiledningen (Christian: «Kan du sjekke hvordan vi ligger ann…»):** Claude gikk gjennom de sju kriteriene med fakta fra repoet. Kriterium 6 (README og kjørbarhet) var det svakeste, og ingen av varseltegnene i kapittel 5 ble funnet. Christian sa «Ja sett igang» til statuslinja, skjermbildet og en kontroll fra fersk kloning:
  - **PR #196** (`621c3f9`, Thomas som reviewer, merges etter #187): `.docs/readme/worldbound-screens.png` viser tre telefonskjermer fra Pages, tatt med et midlertidig Playwright-skript som ikke er committet. Statuslinja i README er oppdatert til 12.12.
  - **Quick start fra fersk kloning** (`c10d826`, ført inn i spec 4.5 i #187): tom npm-cache og tom mappe for Playwright-nettleseren, macOS, Node 26.8.1. Alle kommandoene gikk i rekkefølge på ca. 1 min: 930/930 enhetstester, dev-serveren svarte og ble stoppet, og 66 e2e. Dette er ikke en test med en person utenfor gruppen.
  - Prøvemerge av #187, #192, #193, #195 og #196 oppå main: ingen konflikter. En oppdatert melding til Thomas ligger på utklippstavlen.
- **Rettet underveis, etter at Christian sa fra:**
  - Skjemaet fikk først detaljer han ikke hadde sagt: et klokkeslett, en mappe, hjelpen han ga ordrett og at testpersonen spurte. Alt dette ble fjernet.
  - Claude regnet først ut 9,5 min ut fra 37 min. Riktig tall er ca. 18 min, regnet ut fra stoppeklokka.
  - Windows-brukernavnet ble fjernet fra rapporten, fordi repoet er offentlig.

### Åpne punkter
- Thomas reviewer og merger #187, #192, #193, #195 og #196 (etter #187) søndag før frysen kl. 17, og bekrefter flyttingen av Stop 4. Han reviewer også `2f68d47`/`c6e5878` i #185.
- #151: føres som kjent begrensning (#195); lukkes som «not planned» etter merge.
- VoiceOver 7a: Passport-skjermen er ikke testet (Story 4.3).
- #194: rettes i #195 (venter review).
- AC1 er ikke oppfylt. Quick start er ikke prøvd av en ekstern tester.
- Christians egne vurderinger i retroen (#185).
- Søndag: docs-PR (README-status og `release-readiness.md`), repo-sjekk på den endelige commiten, release-tag og rydding.
