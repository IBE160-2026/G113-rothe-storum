# Refleksjonsrapport – Programmering med KI (UTKAST)

> **Fargekoding (midlertidig – fjernes før innlevering):** 🟦 fakta formulert av Claude (sjekkes) · 🟨 stikkord/eksempler fra Claude (råstoff) · 🟥 inneholder en vurdering formulert av Claude (skriv om eller fjern) · ⚠️ utdatert · 🟩 ikke skrevet ennå (`TODO`, spørsmål) · 🟧 Christians tekst · 🟪 Thomas sin tekst (godkjent av ham). Merket står først i hvert avsnitt eller punkt; underpunkter har samme farge som punktet over.

> 🟦 **Om dette utkastet.** Laget med Claude Code (Opus 5.5) 2026-11-29 etter malen i [`.docs/reference/reflection-report-template.md`](reference/reflection-report-template.md). Oppdatert 2026-11-30 med det som har skjedd siden (mergene 29.11, gatetegningene i #112 og Story 2.5), 2026-12-11 med tall og stikkord for 8.–11.12, og 2026-12-13 med stikkord for 12.–13.12. 2026-12-13 ble også Thomas sin del lagt inn (3.2 og 7.4), skrevet ut fra Thomas sine egne svar i retrospektiven (#185), med tall om hans arbeid fra GitHub. Fakta i kapittel 1–3 er hentet fra repoet, og kilden står i parentes. Kapittel 4–7 har bare **stikkord og eksempler fra repoet** og **spørsmål dere svarer på med egne ord**. Meningene og refleksjonene der skal være gruppens egne. I 7.4 er Thomas sin del skrevet ut fra hans egne svar, og Christian sin del er tom med vilje.
>
> 🟦 **KI-regelen for rapporten (bekreftet av Christian 2026-12-12):** KI-hjelp er tillatt og oppfordres til det tekniske (fakta, tall, kilder, struktur), men refleksjonen og analysene skal være gruppens egne. KI skal brukes målrettet og fornuftig. Derfor har Claude bare lagt inn fakta med kilder, tall og spørsmål; vurderingene i kapittel 3.3 og 4–7 og hele 7.4 skrives av dere.
>
> 🟩 **Før innlevering:** skriv åpent i 5.2 hvordan KI er brukt i rapporten. Fjern denne boksen og alle `TODO`-merker. Tall som endrer seg (tester, PR-er, commits) skal oppdateres på innleveringsdagen.

## 1. Gruppeinformasjon

🟦 **Gruppenavn:** G113 – Worldbound (IBE160-2026/G113-rothe-storum)

**Gruppemedlemmer:**

- 🟦 Thomas Rothe – throt0705@himolde.no
- 🟩 Christian Storum – `TODO` [Student-ID/E-post]

🟩 **Dato:** `TODO` [DD.MM.ÅÅÅÅ]

---

## 2. Utviklingsprosessen

### 2.1 Oversikt over prosjektet

🟦 WORLDBOUND: NOMAD er et nettleserbasert reisespill for mobil. Spilleren starter i Bergen med €1 500 og 30 dager, reiser mellom destinasjoner med fly, tog eller buss, bruker bydager på severdigheter og samler stempler i passet. Målet er å komme hjem i tide med nok stempler (PRD).

🟦 Prosjektet hadde to mål fra starten (product brief):

1. 🟦 **Produktmålet:** et lite, men helhetlig spill som kan spilles fra start til slutt.
2. 🟦 **Forskningsmålet:** å undersøke hvordan KI-agenter fungerer gjennom hele utviklingssyklusen, etter prinsippet «AI proposes, humans decide», med sporbarhet i Git fra prompt til rettet versjon.

🟧 Vi valgte dette prosjektet, fordi vi tenkte det kunne være kult å prøve å lage et spill inspirert av et klassisk reisespill fra slutten av 90-tallet. Vi tenkte at med dagens teknologi og verktøy, ville vi kunne lage bedre grafikk, og flyt i spillet. Vi valgte det også fordi at alle andre prosjekter vi så på, følte vi at det var et stort behov for en database, eller materiale vi ikke hadde tilgang til. Med valget av denne oppgaven, ville alt vi trengte være tilgjengelig på internett, og i vår egen fantasi.

### 2.2 Arbeidsmetodikk

**Oppgavefordeling.**

🟧 Vi fordelte oppgavene etter hvert som de oppstod, og etter veiledning fra Claude og BMAD-rammeverket. Etter et innledende møte der vi ble enig om prosjekt og retning, startet vi å utforske litt hver for oss, før vi slo det sammen til Product brief og etter hvert PRD når product brief var godkjent. Vi brainstormet, foreslo for hverandre, og staket ut en kurs. Etter det foreslo Claude og BMAD en fordeling, som vi ble enige om (#5, justert i #11). Etter hvert som vi nærmet oss fristen tok den som hadde overskudd unna oppgaver. Den andre var hele tiden involvert i prosessen, med reviews, tester, innspill og bidrag.

**Samarbeid og verktøy:**

🟧 Vi brukte Git og GitHub i tråd med faglærers krav. Dette fungerte bra med PR-er og issues. I tillegg har vi hatt jevnlig kommunikasjon over Teams med dialog, screenshots og instruksjoner fra Claude. Da slapp man å leite opp ting, og det som ble postet på Teams, var direkte kommunikasjon mellom oss. I tillegg har vi hatt videomøter over Teams, når det har vært viktige ting som måtte avklares, eller dersom vi har hatt misforståelser i kommunikasjonen. Det digitale samarbeidet har fungert utmerket.

**KI i prosessen:**

🟦 Claude Code (Opus 5.5) gjorde det meste av det praktiske arbeidet i BMAD-arbeidsflyten: planleggingsdokumenter, specer, kode, tester og tekniske reviews. Vi bestemte krav, systemvalg og prioriteringer, og godkjente og merget hver PR. Reglene sto i `CLAUDE.md`: KI skulle ikke dikte opp historikk eller påstå at noe var testet uten å ha kjørt testen, og skulle ha et eksplisitt «ja» før den skrev filer, committet eller pushet. Hver økt ble logget i `.logs/` (ca. 135 logger), og åpne punkter ble ført som GitHub-issues. Per 13.12 har `main` 754 commits (615 fra Christian og 132 fra Thomas) og 95 mergede PR-er.

🟧 **Hvordan det var å styre KI (Christian):** Regelen om eksplisitt ja ga god kontroll. KI er god på å oppsummere og vise de viktigste punktene. En gamechanger var tipset fra faglærer om å få KI til å lage visualiseringsmodeller i SVG-format av arbeidsprosessene vi holdt på med.

🟧 Jeg sjekker KI sitt arbeid etter beste evne. Når noe høres galt ut eller ser feil ut, må man gå det etter i sømmene. Hvis man ser på det store bildet, er det lett å vite når man skal stole på KI og når ikke. Dersom man er usikker, kan man alltids pause, grave litt dypere, eller be om en anbefaling eller brainstorming. Det var fint når KI satte begrensninger for hva som var realistisk å oppnå i forhold til tid og arbeidskapasitet tilgjengelig.

🟧 Noen ganger gikk det for fort, men da ble det også feil, eller ikke slik man hadde tenkt, slik at man måtte spole tilbake for å rette opp i feilene. Det førte til mye ekstra arbeid. Mot slutten var det viktigere å jobbe rolig og fornuftig, litt og litt, slik at ting satt med en gang.

🟧 Det hendte at jeg godkjente uten å forstå alt, når Claude ba meg gå gjennom stegene og så spørre om noe var uklart. Men etter hvert blir man bedre på å se over kode, sjekke tester og få KI til å forklare og utbrodere. Som alt annet er det en prosess. Man blir bedre til å styre KI etter hvert, gir den større oppgaver og mer frihet, samtidig som man beholder kontroll og har det overordnede å målet i sikte.

### 2.3 Teknologi og verktøy

- 🟦 **Frontend:** React og TypeScript (`strict`), bygget med Vite, og CSS Modules med design-tokens i `tokens.css` (AD-9).
- 🟦 **Backend:** ingen. Appen er statiske filer. Spillreglene er en ren funksjonell kjerne i `src/rules/` (AD-1, AD-2).
- 🟦 **Data:** spillinnholdet ligger som JSON i `content/` og valideres med zod (AD-7). Den eneste lagringen er `localStorage` bak én adapter (AD-8): navn og intro-flagg, og fra Story 6.1 hele reisen (autosave, #150). Lagring av en reise ble først bevisst flyttet til utvidelsen (Decision L), og så tatt inn igjen i siste uke (#140, #147).
- 🟦 **KI-verktøy:** Claude Code (Opus 5.5) med BMAD-skills. Det gjelder blant annet `bmad-prd`, `bmad-architecture`, `bmad-build` og `bmad-review` med parallelle review-lag (adversarial, edge-case, verification-gap), i tillegg til `sesjonslogg`.
- 🟦 **Testing:** Vitest, Testing Library og Playwright.
- 🟦 **Kodekvalitet:** ESLint (`--max-warnings 0`) og Prettier.
- 🟧 **Tidlig fase (før product brief):** Vi brukte ChatGPT til å utforske mulighetene før vi skrev product brief, og som teknisk hjelp, helt til vi fant ut at det var bedre å bare bruke Claude. Vi så videoer av Backpacker 2 på YouTube og søkte på Google etter nyere versjoner. Pitchen vår på 10 lysbilder fra september ligger i repoet (`imports/`).
- 🟦 **Valg av stakk:** Pitchen planla Python, Docker og Supabase. Faglærer anbefalte i tilbakemeldingen på product brief (6.10) en enkel nettleserapp i TypeScript med lagring i nettleseren, og å vente med Supabase og Python. KI-agenten foreslo Vite, React og TypeScript i arkitekturen, og Thomas godkjente det i reviewen av PR #4.
- 🟧 **Editor og KI-assistent:** Begge brukte VS Code. Thomas kjørte Claude Code i Terminal på Mac. Christian brukte Claude Code både i Terminal og i VS Code.
- 🟦 **Enheter vi testet på:** Mac (begge), iPhone (Safari med VoiceOver, og Vivaldi i mobiltesten for `v1.0-core`), Android (Samsung Galaxy S25 Ultra med Chrome, #151) og en Windows 11-PC med Edge (README-testen). Firefox er ikke testet.
- 🟦 **Andre verktøy:** BMAD, GitHub CLI (`gh`), GitHub Actions, GitHub Pages (den publiserte utgaven), Python (skriptene som tegnet gate- og quizbildene som SVG) og Microsoft Teams (se 2.2).

🟩 `TODO`: hvorfor dere godtok forslaget om stakken (én eller to setninger).

### 2.4 Utviklingsfaser

**Fase 1: Planlegging (september – 19. november)**

- 🟦 **Product brief** (15. september). Faglærer ga tilbakemelding 6. oktober:

  - reglene måtte konkretiseres;
  - innholdsmengden måtte bestemmes;
  - det trengtes én primærspiller.

  Briefen ble revidert 12.–13. oktober.
- 🟦 **PRD** (13. oktober) med beslutninger før utvikling. Faglærer ga tilbakemelding 12. november.
- 🟦 **UX:** Thomas skrev UX-spesifikasjonen for kjerneskjermene på mobil. DESIGN- og EXPERIENCE-dokumentene ble deretter laget i `ux/` og `ux-designs/`.
- 🟦 **Arkitektur, epics og sprint-plan** (13. november), med tidslinjen S0–S4 frem mot 15. desember. Planen ble rettet etter Thomas sin review av PR #4. UI startet da allerede i S1, så S2 ikke skulle bli overbelastet.
- 🟦 **Konkurrentresearch og idémyldring om lagring** (16. november). KI anbefalte autolagring i kjernen, men gruppen avviste det og la lagring i utvidelsen (Decision L).
- 🟦 **KI-bruk:** BMAD-skills for brief, PRD, arkitektur, UX, epics og sprint-plan. Promptene og beslutningene står i sesjonsloggene og i `.memlog.md` i hver planleggingsmappe.
- 🟦 **Viktige prompts (stikkord, samlet fra loggene 12.12).** «Ordrett» betyr at brukerens egne ord står i kilden; «referat» betyr at loggen gjengir forespørselen. Ingen `.memlog.md` har ordrette prompts, og Thomas sine logger har nesten bare referater.

  1. Okt, gruppen (referat): spillet skal ikke beskrives som bare en web-app, men som et responsivt nettleserspill for PC, nettbrett og mobil. → scope i briefen skrevet om.
  2. 13.10, Thomas (referat): en siste KI-kvalitetssjekk av UX-spesifikasjonen før første commit. → 5 rettelser; KI-forslag som var merket som beslutninger, ble merket om.
  3. 13.11, Christian (ordrett): «Ingen commit/push uten eksplisitt godkjenning». → arbeidsregelen for hele prosjektet.
  4. 13.11, Christian (ordrett): «Never claim that functionality has been tested unless the tests have actually been executed.» → loggene skiller mellom det som ble kjørt og det som ikke ble kjørt.
  5. 16.11, Christian (referat): reisekoden fra idémyldringen ble avvist, og Christian ba om en anbefaling i stedet for MoSCoW-tabellen. → lagring etter hver handling ble Must (#13).
  6. 19.11, Christian (ordrett): «løse problemene med arkitekturen først». → arkitekturen rettet før code review av 1.2.
  7. 28.11, Thomas (referat): finn hvorfor testen av bydagen av og til får tidsavbrudd, og rett det «uten å svekke testen». → rettelsen av #82.
  8. 28.–29.11, Christian (ordrett): «Sett igang med alle punktene», etter at gatetegningene ble vurdert mot NFR-8. → NFR-8 «ikke godkjent» og nye tegninger i #112.
  9. 30.11, Christian (ordrett): «Tenk at dere er designere, arkitekter og turister på tur.» → instruksen til tegne-agentene (chat-historikk 30.11, ikke i loggene).
  10. 2.12, Thomas (ordrett, Teams): «Jeg godkjenner at vi skal gjøre alt digitalt…» → hele playtesten digital (#137).
  11. 6.12, Christian (referat): ukesplan for Epic 5–7; Christian ga opp to av sine egne idéer etter at Claude sa imot. → planen for siste uke (#140).
  12. 10.12, Christian (ordrett): «Første utkast er langt ifra bra nok». → én design-subagent per quiz-tegning.
- 🟩 `TODO`: velg hvilke prompts som skal med, og skriv hvorfor de var viktige for *dere*.

**Fase 2: Utvikling (16. november – nå)**

- 🟦 **Arbeidsflyten per story:**
  1. `bmad-build` skriver en spec i `.docs/implementation-artifacts/spec-*.md`, med «elicitation» for å finne kanttilfeller.
  2. Implementasjon med tester i samme PR (AD-10).
  3. Review med flere review-lag.
  4. Hvert funn sjekkes mot koden og føres i specens «Review Triage Log» som rettet, avvist eller utsatt.
  5. Walkthrough, og review fra det andre medlemmet.
- 🟦 **S1:** regelkjernen (1.3, 1.4, 2.1, 3.1) og de første skjermene (1.5, 1.6).
- 🟦 **S2:** spillbart UI (1.7, 2.3–2.5, 3.2, 3.3).
- 🟦 **S3:** tester (4.1, 4.2), tilgjengelighet (4.3) og playtest (4.4).
- 🟦 **Avvik fra planen** ble skrevet ned:
  - S0 ble forlenget (sprint-plan);
  - et sprint change proposal ble laget 25. november;
  - arbeidsdelingen ble justert (#11).
- 🟦 **Status 30. november:**
  - åtte PR-er ble merget 29. november, blant dem 2.4 (#91), 3.3 (#101), e2e-testene (#95) og planen for playtesten (#109);
  - `sprint-status.yaml` ble oppdatert på `main` etterpå. Statusen for 4.2 og 4.4 ble satt ut fra Thomas sine egne PR-tekster. I dag står begge som `done` i `sprint-status.yaml`: 4.2 ble levert i Thomas sin PR #95 (merget 29.11), og 4.4 ble satt til `done` 12.12 etter Thomas sin beslutning i reviewen av retrospektiven (#185);
  - åpne PR-er til review: 2.3 med gatetegningene (#112), 2.5 (#124), 3.2 (#114) og #128. 4.5 (#102) og denne rapporten (#126) er draft;
  - ingen playtest er kjørt ennå (4.4).
- 🟦 **Tillegg 8. desember (stikkord, tall oppdateres ved innlevering):**
  - **Playtesten (4.4):** gjort digitalt med et eget playtest-bygg (4.6, #135, #137). Thomas godkjente skriftlig at alt kunne gjøres digitalt. Fem spillere 2. desember: SM-2 bestått (5 av 5 fullførte uten hjelp), SM-2b ikke bestått (1 av 5 svarte ja) (#138).
  - **Siste uke planlagt på nytt** 6. desember med `bmad-brainstorming` (#140) og `bmad-correct-course` (#147). Decisions R–U: 30 dager beholdes som et dokumentert avvik fra Decision J; autosave (6.1) først, deretter Work batch 1; to faktasjekk-agenter med review-tabell; rangtitler. Det er fire review-stopp, og «godkjent med endringer» er bindende.
  - **Sikkerhetspunkt:** taggen `v0.9-pre-extension` (Thomas sin anbefaling).
  - **Startet i siste uke:** 6.1 autosave (#150), 5.1 Work-reglene (Thomas, spec #143 og kode #146), 5.2 spørsmål for København og Paris, og Pages-workflowen (#153).
- 🟦 **Tillegg 11. desember (stikkord, tall oppdateres ved innlevering):**
  - **Release `v1.0-core`:** release-PR #169 med sjekkliste og prøveintegrasjon. 10.12 ble #159, #152, #153, #150 og #169 merget i fast rekkefølge, med grønn CI etter hver. Mobiltesten ble først simulert i Chrome, så gjort på en ekte iPhone (Vivaldi, WebKit): 8 av 8 steg OK. Android er ikke testet. Taggen ble satt på `6f904c9` etter go fra Thomas på #140. Thomas sin manuelle sjekk i Chrome på Mac er ført i #170.
  - **Bufferen byttet 10.12:** lydeffektene og postkortet ut, Work batch 2 og kartet (#160) inn som valgfri buffer. Thomas svarte først nei, og endret til ja etter en samtale med Christian. D3 ble endret etter forslag fra Claude: sight-spørsmålene gjenbruker polaroidene, så det trengs 12 nye tegninger i stedet for 20 (PRD §9.2).
  - **Work i `main`:** 5.1 (#146) og 5.3 (#168) merget 10.12, og 5.2 batch 1 (#161: København, Paris, Tokyo, London) 11.12. `sprint-status.yaml` er oppdatert.
  - **Batch 2 merget 11.12:** #181 (Roma, Istanbul, New York, Sydney, 60 spørsmål og 12 tegninger) ble merget samme dag, og Epic 5 er satt til ferdig i `sprint-status.yaml`. Batch 2 har ingen egen spec; avviket er dokumentert i #171.
  - **Åpent 11.12:** kartet (#160) er ikke merget. (Merget 12.12 i #184.)
- 🟦 **Tillegg 12.–13. desember (stikkord fra PR-ene):**
  - **Merget 12.12:** åtte PR-er, blant dem kartet (#184), to faktarettelser (#186), gjenopptatt skift (#183), Thomas sin manuelle sjekk på Mac (#170), Worldbound ved 7 stempler (#189) og VoiceOver-sjekken av Work-skjermene (#191, #166).
  - **README-testen (4.5, AC1):** kjørt 12.12 av en person utenfor gruppen, på Windows 11 med Edge. Stoppeklokka viste 45:38, og uten spillingen tok testen ca. 18 min. Første forsøk ble stoppet fordi README ikke hadde noe `git clone`-steg, og testpersonen trengte hjelp etter Install. Christians vurdering: **AC1 ikke oppfylt**. README fikk deretter en Quick start med Pages-lenken først og Git/Windows i forutsetningene, og Claude sjekket Quick start fra en fersk kloning på macOS (ca. 1 min; ikke en test med en person utenfor gruppen) (#187).
  - **Funn fra README-testen:** «Map» øverst i albumet åpnet fra Day complete gikk ikke rett tilbake (#194, rettet i #195), og dobbel Back på Android forlot spillet (#151, ført som kjent begrensning). Testpersonen forventet «goal reached» etter å ha ringt hjem med 5 stempler; det er riktig etter reglene.
  - **Manuelle tester av Christian:** VoiceOver på iPhone over UJ-1 (12.12; Day complete ble lest to ganger, rettet i #192), tastatursjekken (#118, #193) og VoiceOver på Passport (13.12, alt som forventet). Story 4.3 ble satt til done (#192).
  - **Plan:** siste merge ble flyttet fra lørdag kveld (Stop 4) til søndag 13.12 før frysen kl. 17, etter Christians beslutning («Thomas kan reviewe og merge imorgen», #187).
  - **Release-forberedelser 13.12:** release-readiness som draft (#197), 63 merget grener slettet på GitHub og `.gitignore` ryddet for maler som ikke ble brukt.
- 🟩 `TODO`: status ved innlevering, inkludert om S4 (utvidelsen) ble gjennomført.

---

## 3. Utfordringer og løsninger

### 3.1 Tekniske utfordringer

**Utfordring 1: Avrunding av priser med flyttall**

- 🟦 **Problem:** overnattingsprisen skulle runde halve euro opp. Med flyttall ble Sydney i budsjettklassen €59 i stedet for €60, fordi `50 × 1.7 × 0.7 = 59.49999999999999`. Resultatet avhang av rekkefølgen multiplikasjonene ble gjort i (#26).
- 🟦 **Løsning:** all prisberegning gjøres med heltall i én funksjon, `accommodationPrice()`, og regelen er skrevet inn i AD-5.
- 🟩 **KI sin rolle:** feilen ble funnet i en walkthrough av PR #21, i en detaljgjennomgang av pengeregningen. Issuen ble opprettet fra Christians konto 18.11 (#26). `TODO` (Christian): så du feilen selv, eller var det KI i walkthroughen?

**Utfordring 2: Tilbake-knappen og ark som lukkes (`popstate`)**

- 🟦 **Problem:** når Polaroid-arket på Day complete ble lukket med ×, Esc eller scrim, ble spilleren sendt til kartet. Årsaken var at `popstate` nådde alle `useBackToClose`-instanser samtidig. En lignende feil ble funnet tidligere: et ekstra trykk før `popstate` gikk to steg tilbake i historikken.
- 🟦 **Løsning:** én eier per `popstate`, rettet i #91.
- 🟦🟥 **KI sin rolle:** feilen ble funnet av e2e-testen for tastatur, som KI skrev i Story 4.2 (#95). I en tidligere review hadde KI mistenkt en lignende race, men den ble forkastet etter sjekk, fordi kartet er `inert` mens arket er åpent. Ikke alle mistanker fra KI var riktige, men noen var det.

**Utfordring 3: Tester som var for trege, og tester som ikke testet noe**

- 🟦 **Problem 1:** en hjelpefunksjon (`applyFrozen`) klonet og sammenlignet hele innholdet i hvert av omtrent 3 000 kall. Det tok omtrent 1 400 ms, mot 72 ms uten.
- 🟦 **Problem 2:** sjekken av 200 % tekst var meningsløs, fordi alle skriftstørrelsene var i `px`. Overskriften var 29 px både med og uten 200 % (#97).
- 🟦 **Løsning:** hjelpefunksjonen ble gjort raskere. Skriftene ble flyttet til `rem` (#98), og testene ble laget slik at de **feiler uten rettelsen** («mutasjonssjekk»).
- 🟩 **KI sin rolle:** KI fant rotårsaken i begge tilfellene. Men KI hadde også skrevet sjekken av 200 % tekst som ikke testet noe. `TODO`: refleksjon.

**Utfordring 4: En merge som Git løste feil uten å si fra** (30. november)

- 🟦 **Problem:** da `main` ble merget inn i 2.5-grenen (#124), markerte Git fire konflikter. To feil til ble slått sammen automatisk, uten konflikt:
  - begge grenene hadde hevet antall FR-1-rader i `EXPECTED_ROWS` fra 7 til 8, og Git beholdt 8. Riktig tall var 9;
  - begge grenene hadde lagt til ikonene `compass` og `info` med ulike streker, så objektet fikk to like nøkler.
- 🟦 **Løsning:** TypeScript og sporbarhetstesten fant begge feilene før commit. Kompasset fra 2.5 ble beholdt fordi det er identisk med mockupen, og valget er ført i specens Spec Change Log.
- 🟩🟥 **KI sin rolle:** KI løste konfliktene og kjørte testene, og fant de to feilene. Det viser at det er testene og typesjekken som fanger slike feil, ikke en gjennomlesning av konfliktene. `TODO`: refleksjon.

**Utfordring 5: To PR-er som var riktige hver for seg, men ikke sammen** (8. desember)

- 🟦 **Problem:** i re-reviewen av Work-reglene (#146) sjekket Claude dem mot autosave (#150). Lagringsskjemaet fjernet felt det ikke kjente, blant dem `questionsUsed`. En reload ville da nullstille spørsmålene i en by, og spilleren kunne tjene penger på de samme svarene igjen. Det bryter FR-16, som Christian sin review av #143 skulle hindre. Begge PR-ene var grønne i CI.
- 🟦 **I samme review:** et åpent skift i en by uten spørsmål kunne låse reisen (`shiftOpen`), slik at ingen handling var lov og reisen aldri sluttet. Funnet av to av tre review-linser hver for seg.
- 🟦 **Løsning:** lagringen ble rettet i #150 (11 nye tester). Låsen ble lagt inn som bindende endring i reviewen av #146, for Thomas å rette.
- 🟩 **KI sin rolle:** feilen i lagringen ble funnet fordi PR-ene ble testet sammen i et midlertidig worktree (802 tester), ikke hver for seg. `TODO`: refleksjon.
- 🟦 **Samme mønster igjen (10.–11. desember):**
  - #161 var grønn alene, men feilet kombinert med `main` etter #146 og #168: 2 feil i `tsc -b` og 3 e2e-tester. Thomas fant det med en lokal merge og ba om endringer (review på #161). Testdataene og e2e-testene ble rettet, og PR-en ble godkjent 11.12.
  - #168 pekte fortsatt mot 5.1-grenen, ikke `main`, og hadde konflikt med 6.1 og #100. Thomas fikk derfor ikke merget den. Konfliktene ble løst ved å beholde begge sider, med 868 enhetstester og 63 e2e grønne.

### 3.2 Samarbeidsutfordringer

- 🟦 **Konflikter i `sprint-status.yaml`:** feltet `last_updated` ga konflikter i nesten alle PR-er. Løsningen var at status bare endres på `main` etter merge (#104, #108).
- 🟦 **Avhengigheter mellom PR-er:** PR-er bygget på hverandre (#91 → #105, #95), og merge-rekkefølgen måtte koordineres (#108 → #111 → #101).
- 🟦 **Review-køen:** Christians PR-er ventet median 14 timer fra de ble åpnet til de ble merget, og den lengste ventet 104 timer. 29. november ventet elleve PR-er med grønn CI på review eller merge.
- 🟪 **Thomas sin opplevelse** (egne svar i retrospektiven, #185): samarbeidet og kommunikasjonen med Christian fungerte godt. Det som var vanskelig, var tiden. Det å vente på den andres review og godkjenning bremset av og til fremdriften, selv om de kontrollene var viktige for kvaliteten.

🟧 **Christians opplevelse:** Det ble en del ventetid på review etter hvert, og det måtte mases og purres en del, men vi er to travle folk, så det er forståelig. I de tidlige fasene hadde jeg plutselig mange reviews å gjøre som jeg ikke var klar over. Dette bedret seg etter hvert som vi begynte å spørre Claude hva som sto utestående, eller kommuniserte direkte med hverandre gjennom Teams. Det var ikke alltid like lett å plukke opp beskjeder gjennom GitHub.

🟧 Fordelingen av arbeidet ble avklart mellom oss. Thomas har jobbet mye med spillreglene, som jeg synes var vanskelig. Mot slutten avklarte vi at den som hadde overskudd, tok mer. Hver gang jeg har stått fast eller trengt hjelp, har Thomas vært tilgjengelig.

🟧 Det er nok eksempler på at det gikk litt fort i svingene, for eksempel at PR-er ble merget uten gyldig godkjenning (#137). Vi skjønte vel ikke helt hvordan prosessen foregikk før vi kom et stykke ut i prosjektet. I ettertid ble vi bedre på å sjekke om ting var klart, og at det ikke oppsto konflikter når vi merget.

🟧 Samarbeidet begynte rolig, kjørte seg litt fast i midten, og på slutten tok det av i en veldig positiv retning, der ting bare ble laget, testet, ordnet og fikset. Vi ble bedre til å sende hverandre oppdateringer om hva vi holdt på med, og hva som måtte gjøres. Kommunikasjon, som det så fint heter.

🟧 De store beslutningene tok vi over telefon. Et eksempel er starten, da vi skulle bli enige om å dele prosjektet i en core- og en extended-del. Et annet er senere, da vi skulle meisle ut veien videre: hva vi skulle ha med, og hvordan vi skulle fullføre prosjektet. Det fungerte fint.

🟧 Hvis vi skulle gjort det igjen, ville jeg satt av bedre tid og blitt enige om faste check-ins eller møter, kanskje bare på ti minutter, slik at man vet hvor man står. Samtidig har vi gitt hverandre rom. Man skjønner når den andre har mye på gang utenom studiet, og at det da kanskje ikke er så lurt å mase om reviews og planlegge fremgang.

### 3.3 KI-spesifikke utfordringer

- 🟦 **Review-funn fra KI som ikke holdt:**

  - Story 1.2: 33 funn, og 18 ble forkastet med begrunnelse;
  - Story 1.4: 27 funn, og 14 ble avvist;
  - stempelkomponenten: 12 av 23 funn ble avvist etter at Christian spurte «sikker?»;
  - 29. november påsto et review-lag at e2e-jobben aldri hadde kjørt i CI. Den hadde kjørt, og 33 av 33 tester besto.
- 🟦 **KI-en som gikk for fort:** Claude skrev at Thomas hadde tatt en beslutning som var gruppens, og la inn et playtest-mål med en grense Claude hadde funnet på. Christian rettet det.
- 🟦 **Faktafeil i innhold:** i Story 2.2 ble 8 av 24 fakta endret etter faktasjekken med websøk. Fire av dem ble endret fordi faktasjekken krevde det: London, Tivoli, Topkapı og Senso-ji. Prompter og svar er lagret i `.docs/content-review/story-2-2-fact-check.md`.
- 🟦 **KI som overser noe:** i CI-oppsettet overså Claude først en advarsel om utdatert kode (`DEP0169`). Den ble bare funnet fordi loggsøket ble kjørt på nytt.
- 🟦 **Påstander om testing:** PR-beskrivelser oppga testtall som ikke lenger stemte med koden (reviewen av #95).
- 🟦 **Gatetegningene (#106, #112):** KI tegnet de åtte gatetegningene som SVG-linjekunst med Python-skript, etter referansefoto fra Wikimedia Commons.

  - Christian avviste første versjon etter NFR-8 29. november. Tegningene ble laget på nytt over fem runder med review-subagenter, og Christian ga rettelser by for by.
  - Christian: «bildene som er revidert av agent, er bedre enn dine første utkast».
  - Feil KI ikke så selv, men som ble funnet ved gjennomgang: Roma «ligner for mye på Paris», Sydney «kunne vært hvor som helst», og i det tyrkiske flagget gikk en fold gjennom halvmånen. Senere pekte stjernen feil vei. Det siste ble funnet av hovedøkten i en forstørret sjekk.
  - Prosessen er dokumentert med kontaktark for hver runde, inkludert ideer som ble forkastet.
- 🟨 **Hvordan det ble håndtert:**

  - hvert funn ble sjekket mot koden før det ble rettet;
  - en triage-logg med begrunnelse per funn;
  - regelen i `CLAUDE.md` om aldri å påstå at noe er testet uten å ha kjørt testen;
  - mutasjonssjekker som viser at testene kan feile.
- 🟦 **Siste uke:**

  - **Claude sa imot to av Christians idéer:** at Work ikke skulle koste dager (bryter SM-3 og SM-C2), og at fakta bare skulle stikkprøves (svekker NFR-8). Christian endret begge. Claude påpekte også at 30 dager avviker fra Decision J, og det ble skrevet ned som avvik.
  - **Christian valgte annerledes enn Claude:** to subagenter var uenige om hvordan quiz-juksing skulle hindres. Claude anbefalte å levere alle fem svarene samlet. Christian valgte ett svar om gangen, fordi det følger FR-15 uten å tolke kravet. Christian valgte også inkrementell modus i `bmad-correct-course`, og Tokyo i stedet for Roma.
  - **Navn:** Claude rådet imot rangtittelen «Backpacker», fordi spillet ikke skal bruke navnet på et annet spill (PRD §1.1), og imot «Traveller», som er standardnavnet på spilleren.
  - **Begrensninger i verktøyet:** tillatelsessystemet i Claude Code stoppet merge av #140 og postingen av reviewen av #146. Christian merget #140 selv, og poster reviewen av #146 selv.
- 🟦 **Siste uke, 9.–11. desember:**

  - **Review av 5.3:** 5 testhull ble lagt til, og 14 funn ble avvist, 9 av dem som feil. Christian satte grensen for «A good day's work.» til 3 av 5 riktige; Claude hadde foreslått 1 av 5.
  - **Quiztegningene (#157):** Christian avviste Claudes egne utkast, og hver tegning fikk deretter sin egen subagent. Hovedøkten sendte tegninger tilbake i flere runder, og fremgangsmåten ble lagret i `QUIZ-PICTURES.md`.
  - **Feil fra Claude som ble rettet:** fire alt-tekster røpet svaret og ble skrevet om før Christian så dem; den første e2e-testen for quizbildet antok feil at q02 ikke hadde bilde (testen ble rettet, ikke koden); Claude tolket et «ok» som godkjenning før Christian hadde sett bildene, og korrigerte det; Claude påsto at Paris og Tokyo gjensto, men de var ferdige.
  - **Godkjenning uten egen testkjøring:** re-checken av #146 bygde på grønn CI og Thomas sin kjøring, og det står åpent i reviewen.
  - **Faktasjekken i batch 2:** to uavhengige subagenter i 3–4 runder og en egen kildesjekk uten Wikipedia; Christian godkjente alle radene (#181). Sjekken fant også upresise fakta i eksisterende `sights.json` (#172).
  - **Driftsfeil:** subagenter stoppet på nettverksfeil (ENOTFOUND) og ble gjenopptatt uten at arbeid gikk tapt.
- 🟦 **Review-funn som ikke holdt (8. desember):** en review-linse påsto at #146 manglet radene for FR-15 og FR-16 i `fr-test-map.md`. Radene fantes; linsen hadde bare fått kodediffen.
- 🟦 **Fra retrospektiven (#185, X3) – menneskelig review som rettet KI, ikke nevnt over:**

  - **Quiz-juksing (5.1):** i specen viste quizen riktig svar før svaret var lagret. En spiller kunne gå ut og ta quizen på nytt med kjente svar, og få €120 hver gang. Christian fant det i sin review av specen (#143), og det ble rettet med ett svar om gangen (#146).
  - **Call home kunne vinne spillet (25.11):** KI-økten (correct course) valgte først alternativ B (strengere straff). Thomas spurte i #70 om en reise som ringte hjem fortsatt kunne telle som «Goal reached», og alternativ E (Call home teller aldri som mål) erstattet B (Decision N).
  - **To «viktige» race-funn i #73** ble nedgradert til «lav» etter at Christian testet dem i Chromium, WebKit, Firefox og på en ekte iPhone (kommentarer på #73, 27.11).
  - **Spec 3.3:** Claudes anbefaling D8 («Traveller's journey») var i strid med EXPERIENCE.md; Christian bestemte at den skulle rettes (R1 i specen).
  - **UJ-2-testen (3.1):** subagentens test gikk en annen vei enn PRD-historien til samme tilstand, og ble skrevet om til å følge PRD-en. *Sjekk:* retrospektiven sier at Christian rettet den; loggen sier bare «jeg rettet».
  - **Absolutte lokale stier** i en spec ble funnet av review-laget Blind Hunter og fjernet før commit.
- 🟦 **Fra retrospektiven (X1) – styring som sviktet:** tre ganger ble det merget uten gyldig godkjenning: #41, #47 og #53 (23.–24.11, uten review), #137 (merget mens Thomas hadde «changes requested», og playtesten kjørte på den commiten) og `b28db9e` (en PRD-endring committet 20 sekunder etter Thomas' godkjenning av #181, etter instruks fra Claude i en parallell økt).
- 🟦 **Fra retrospektiven (X4) – reviews skrevet av KI:** mange reviews ble formulert av Claude og lagt ut fra deres kontoer, med en signatur om at den tekniske sjekken er Claudes og beslutningen er deres. Noen sier «delegated authority for this session» (#150, #152, #153, #161, #168, #169). I #135 nektet den KI-skrevne reviewen å godkjenne fordi PR-en hadde endret omfang, og Thomas la til fem egne beslutninger.
- 🟦 **12. desember – balansetesten (#148):**

  - Søket viste at 8 stempler («Worldbound») ikke kan nås: det mangler €45. Claude anbefalte først å beholde tittelen og dokumentere funnet (som planen sa), og laget så en spec for å øke betalingen fra €24 til €25. En uavhengig review fant 18 tester som ville feile.
  - Christian spurte om severdigheter kreves for stempel, og foreslo så å flytte tittelgrensen i stedet. Fem elicitation-metoder viste at €25 bare ville gitt én rute uten feil svar, og at en regel om maks 7 stempler ville gitt samme utfall som å flytte tittelen, men med mer kode. Christian valgte å flytte tittelen til 7, og Thomas godkjente det (alternativ D; #189, merget 12.12).
  - Claude skrev et klokkeslett i en logg uten å sjekke klokka (08:15 i stedet for 07:54), og en påstand om at kartet «ikke var startet» uten å sjekke. Begge ble rettet.
  - Claudes første versjon av balansetesten feilet også i et case som ikke skulle feile; mutasjonssjekken med €25 avslørte det.
- 🟦 **12.–13. desember – feil fra Claude som ble rettet:** de tre første ble rettet etter at Christian sa fra; de to siste fant Claude selv, den ene fordi Christians svar ikke stemte med skjemaet.

  - Skjemaet fra README-testen fikk først detaljer Christian ikke hadde sagt: et klokkeslett, en mappe, hjelpen han ga ordrett og at testpersonen spurte. Alt ble fjernet.
  - Claude regnet først ut 9,5 min ut fra 37 min; riktig tall var ca. 18 min, regnet ut fra stoppeklokka.
  - Et Windows-brukernavn ble fjernet fra testrapporten fordi repoet er offentlig.
  - VoiceOver-skjemaet for Passport (13.12) hadde feil forventning i ett punkt: Claude hadde lest Playwright-snapshotet feil (albumkortets navn erstatter innholdet). Christian hørte noe annet enn skjemaet sa, og feilen er forklart i rapporten (#192).
  - I utkastet til release-readiness (13.12) skrev Claude to ting som ikke sto i loggen («observed by Christian» og «lint ok» for prøvemergen); de ble fjernet før commit.

🟩 `TODO`: velg 2–3 av disse som de viktigste, og skriv hva *dere* lærte av dem.

---

## 4. Kritisk vurdering av KI sin påvirkning

> 🟨 Stikkord fra repoet → **dere skriver vurderingen.**

### 4.1 Fordeler med KI-assistanse

**Effektivitet og produktivitet:**

- 🟨 **Eksempler fra repoet:**
  - 🟨🟥⚠️ 855 commits på `main`, 82 merget PR-er, 886 enhetstester, 68 e2e-tester og 32 playtest-tester grønne i CI (per 11. desember), for to personer på omtrent fire uker med utvikling;
  - specer, tester og review per story;
  - faktasjekk av innholdet med websøk.
- 🟩 **Spørsmål:** Hvilke oppgaver gikk raskest? Hvor sparte dere ikke tid, for eksempel fordi dere måtte sjekke review-funn eller løse merge-konflikter?

**Læring og forståelse:**

- 🟨 **Eksempler:** heltallsaritmetikk for penger (AD-5), tilgjengelighet (`rem`, kontrast, fokus, `inert`) og historikken i nettleseren (`popstate`).
- 🟩 **Spørsmål:** Hva forstår dere nå som dere ikke forsto før? Hva har dere bare fått forklart, uten å forstå det selv?

**Kvalitet på koden:**

- 🟨 **Eksempler:**
  - arkitekturreglene AD-1 til AD-10 blir håndhevet, blant annet med en ESLint-regel som holder `rules/` fri for UI;
  - review-lagene fant ekte feil, som fargeflaten over tallet i stempelkomponenten og det doble steget tilbake i historikken;
  - re-reviewen av #146 fant en lås i reisen og et hull mellom Work og autosave før merge (se 3.1, utfordring 5).
- 🟩 **Spørsmål:** Ville koden vært like konsekvent uten KI?

### 4.2 Begrensninger og ulemper

🟨 **Kvalitet og pålitelighet:** se 3.3. Omtrent halvparten av review-funnene ble avvist i flere runder. Også i siste uke var minst ett funn feil, fordi linsen bare så en del av endringen (8. desember). I reviewen av 5.3 ble 14 funn avvist og 5 testhull tatt.

- 🟨🟥 **Flere eksempler (retrospektiven, X3):** quiz-juksing i 5.1-specen, Call home som kunne vinne spillet, en spec-anbefaling i strid med EXPERIENCE (3.3, D8) og to race-funn som var overdrevne (#73). Alle ble funnet av et menneske, ikke av KI-reviewen (se 3.3).
- 🟨🟥 **KI som foreslår for raskt (12.12, #148):** Claude laget en spec for å øke betalingen før alternativene var undersøkt; det var Christians spørsmål og forslag som førte til en enklere løsning (se 3.3).
- 🟩 **Spørsmål:** Hva betyr det for hvor mye dere kan stole på KI som reviewer?

**Styring og ansvar:**

- 🟨 **Eksempler:**
  - tre tilfeller av merge uten gyldig godkjenning, ett av dem etter instruks fra KI i en parallell økt (retrospektiven, X1);
  - reviews skrevet av KI og lagt ut fra deres kontoer, med signatur (X4);
  - tillatelsessystemet i Claude Code stoppet enkelte handlinger, som en push til `main` uten eksplisitt ja.
- 🟩 **Spørsmål:**
  - Hvem eier en review som KI har skrevet og dere har lagt ut?
  - Ble godkjenning en vane snarere enn en kontroll? Hva ville stoppet det (for eksempel branch protection med «dismiss stale approvals»)?

**Avhengighet og forståelse:**

- 🟩 **Spørsmål:**
  - Kunne dere forklart regelkjernen eller `useBackToClose` uten KI?
  - Var det steder dere godkjente uten å forstå?

**Kreativitet og problemløsning:**

- 🟨 **Eksempler:**
  - Christian sto for alle ideene i idémyldringen om lagring. KI kom med ett forslag (en reisekode), og det ble avvist;
  - forslaget «CPH» på stempelet ble avvist til fordel for hele bynavnet;
  - gatetegningene: regelen i EXPERIENCE var, fritt gjengitt, vanlige gater og ikke landemerker. Christian endret retningen til byenes kjente gater, med begrunnelsen at «brukerne måtte få en følelse av at de var i den byen de faktisk var der. Med den originale teksten, ble det bare åtte gangsk like gater». Den låste teksten ble stående, og avviket er dokumentert (spec-gh-106, NFR-8 i `public/assets/streets/README.md`);
  - instruksen til tegne-agentene var Christians: «Tenk at dere er designere, arkitekter og turister på tur.» (chat-historikk 30.11, ikke i loggene)
- 🟩 **Spørsmål:** Styrte KI hvilke løsninger dere vurderte?

### 4.3 Sammenligning: Med og uten KI

- 🟩 **Spørsmål:**
  - Hvor mye av omfanget hadde dere klart uten KI?
  - Hvilke deler ville vært lettere uten, for eksempel fordi det var mindre å sjekke?
  - Hadde sluttresultatet vært bedre eller dårligere?

### 4.4 Samlet vurdering

- 🟩 **Spørsmål:** Var KI netto positivt? Hva er den viktigste lærdommen?
- 🟨🟥 **Stikkord:** «KI foreslår, mennesker bestemmer» fungerte bare fordi beslutningene ble sjekket og skrevet ned.

---

## 5. Etiske implikasjoner

> 🟦 Stoff i addendumet til briefen (§ Ethics) og i repoet → **dere skriver drøftingen.**

### 5.1 Ansvar og eierskap

- 🟦 **Fra addendumet:** gruppen har ansvaret for koden, kvaliteten, testene, innholdet og valgene, uansett hvor mye KI har bidratt.
- 🟦 **Opphavsrett:**
  - hver severdighet og hvert foto har feltene `source`, `author` og `licence` (AD-7);
  - README har en egen seksjon om kreditering av innhold og bilder;
  - spillet skal være uavhengig av Backpacker 2, med inspirasjon, men uten kopiering;
  - gatetegningene er tegnet etter fotografier fra Wikimedia Commons. Er fotoet CC BY eller CC BY-SA, er tegningen CC BY-SA 4.0. Er fotoet i det fri eller CC0, er tegningen CC0. Seks tegninger er CC BY-SA og to er CC0, og fotografen og lisensen står i `content/destinations.json` (#112). Underveis ble lisensen for København rettet fra CC0 til CC BY-SA.
- 🟩 **Spørsmål:** Hvem eier koden KI har skrevet?

### 5.2 Transparens

- 🟦 **Eksempler:**
  - sesjonslogger for hver økt;
  - «Co-Authored-By: Claude» på commits;
  - KI-styring nevnes i PR-beskrivelsene;
  - tilbakemeldingene fra faglærer er merket «utarbeidet med KI-støtte»;
  - prosessen bak gatetegningene er lagt i repoet som kontaktark per runde, med det som ble forkastet og rettet (#112).
- 🟪 **Fakta om 7.4 (Thomas):** refleksjonene kommer fra Thomas (svarene i retrospektiven #185 og avklaringer 13.12). Claude Code ordnet og plasserte dem, rettet språket og koblet dem til PR- og issue-numre fra GitHub. Thomas har lest og godkjent teksten 13.12.2026. Det samme gjelder Thomas sitt avsnitt i 3.2.
- 🟩 `TODO`: skriv med egne ord hvordan KI er brukt i rapporten: Claude Code samlet fakta, tall og kilder fra repoet og laget stikkord og spørsmål; refleksjonen og analysene er deres egne (emnet tillater KI-hjelp til det tekniske).
- 🟩 **Spørsmål:** Hva hadde skjedd om dere ikke var åpne om KI-bruken?

### 5.3 Påvirkning på læring og kompetanse

- 🟩 **Spørsmål:** Hvilke ferdigheter øvde dere *ikke* på fordi KI gjorde det? Hvordan balanserte dere tempo mot læring?

### 5.4 Arbeidsmarkedet

- 🟩 Ingen kilde i repoet. Dette er deres egne refleksjoner.
- 🟩 **Spørsmål:** Hvilke roller blir viktigere? Pek gjerne på det dere selv gjorde mest av: spesifisere, reviewe, teste og bestemme.

### 5.5 Datasikkerhet og personvern

- 🟦 **Fra repoet:**
  - ingen hemmeligheter i repoet (`.gitignore` utelukker `.env`);
  - appen lagrer navn, intro-flagg og, fra Story 6.1, reisen (autosave) lokalt i nettleseren; ingenting sendes til en server;
  - i faktasjekk-dokumentet ble den lokale stien redigert bort;
  - `CLAUDE.md` og minnet sier at KI ikke skal sende personopplysninger til eksterne tjenester;
  - planen for playtesten bruker P1–P5 i stedet for navn (reviewen av #109).
- 🟩 **Spørsmål:** Hvilke data delte dere med Claude, for eksempel hele repoet, e-post og filstier? Hva er risikoen?

---

## 6. Teknologiske implikasjoner

### 6.1 Kodekvalitet og vedlikehold

- 🟨 **Eksempler:**
  - streng arkitektur som håndheves (ESLint, `strict`, ingen TODO eller `any` i `src/`);
  - mappetreet i ARCHITECTURE-SPINE hang etter koden (#125);
  - e2e-hjelpefunksjonene ble duplisert på tvers av filer (reviewen av #95).
- 🟩 **Spørsmål:** Blir KI-kode vanskeligere å vedlikeholde? Var den lett å feilsøke?

### 6.2 Standarder og beste praksis

- 🟨 **Eksempler på svake KI-løsninger:**
  - skriftstørrelser i `px`, som brøt med 200 % tekst (#97);
  - prisregning med flyttall (#26);
  - tester som passerer før skjermen er tegnet (reviewen av #95);
  - `.check({ force: true })`, som hopper over Playwrights sjekk av om et element kan klikkes.
- 🟩 **Spørsmål:** Hva lærte dere om å validere forslag fra KI?

### 6.3 Fremtidig utvikling

- 🟩 **Spørsmål:** Hvilke anbefalinger har dere for KI i utvikling? Hvilke ferdigheter blir viktigere?

---

## 7. Konklusjon og læring

### 7.1 Viktigste lærdommer

🟩 `TODO`: 3–5 punkter med egne ord. Mulige tema fra repoet:

- 🟨 Funn fra KI må sjekkes før de rettes.
- 🟨 Tester må kunne feile.
- 🟨 Planer må holdes oppdatert.
- 🟨 Små PR-er og avhengighetene mellom dem.

### 7.2 Hva ville dere gjort annerledes?

- 🟩 **Tekniske valg:** `TODO`. For eksempel `rem` fra start, eller felles hjelpefunksjoner for testene fra start.
- 🟩 **Bruk av KI:** `TODO`.
- 🟩⚠️ **Samarbeid og organisering:** `TODO`. For eksempel å reviewe fortløpende, så køen ikke vokser, og en jevnere commit-historikk. 311 av 390 commits kom i uke 47–48.

### 7.3 Anbefalinger

🟩 `TODO`: råd, fallgruver og beste praksis til andre studenter.

### 7.4 Personlig refleksjon (individuelt)

**Thomas Rothe:**

> 🟪 **Om teksten:** refleksjonene under kommer fra Thomas, fra svarene hans i retrospektiven 12.12 (#185) og hans egne avklaringer 13.12. Avsnittet om hva han har lært, er hans egen formulering. Claude Code (Opus 5.5) har satt dem sammen, ordnet dem og rettet språket, og koblet dem til eksempler fra GitHub (PR- og issue-numrene). Thomas er ansvarlig for innholdet. Han har lest og godkjent teksten, sammen med sitt avsnitt i 3.2, 13.12.2026.

🟪 Det meste fungerte bra i prosjektet. Samarbeidet og kommunikasjonen med Christian var gode, og det gjorde det lettere å dele arbeidet og ta beslutninger underveis.

🟪 Jeg hadde ansvaret for flere av skjermene i spillet (startskjermen, kartet, reisen, ankomstkortet og bydagen: #44, #63, #73, #83, #91), for e2e-testene (#95), for tilgjengelighetsrunden (#98, #99, #105, #110, #127, #132, #133) og for Work-reglene (spec #143 og kode #146). Det meste av dette gjorde jeg sammen med Claude Code, og det jeg sitter igjen med, er først og fremst erfaring med hvordan man jobber med KI-agenter i et team. Når KI-en forsto instruksene og gjorde det den skulle, var den svært effektiv og nyttig. Men det var ikke alltid slik. Ett eksempel fra mitt eget område: en test for 200 % tekst, skrevet av KI, testet ingenting, fordi skriftstørrelsene fortsatt var i `px`. Det ble rettet ved å flytte skriftene til `rem` (#97, #98).

🟪 Claude gjorde mange av de tekniske reviewene mine og skrev review-kommentarene på GitHub på mine vegne. Det fungerte godt og gjorde prosessen mer effektiv.

🟪 Det som var mest krevende, var tiden. Vi hadde en regel om at den andre skulle reviewe og godkjenne før merge, og jeg måtte av og til vente på det før jeg kom videre. Likevel mener jeg at kontrollene var viktige for kvaliteten. Da jeg reviewet batch 1 av Work-innholdet (#161), var PR-en grønn alene, men feilet sammen med `main`, og det ble rettet før merge. Jeg så også hva som skjer når kontrollen hoppes over: en merge uten gyldig godkjenning kan gi ekstra arbeid når noe må rettes i etterkant. #137 ble merget mens jeg hadde bedt om endringer, og statusen for 4.6 måtte senere trekkes tilbake (`5f443e7`).

🟪 Det viktigste jeg har lært, er hvor effektivt KI kan brukes i utviklingsarbeid når oppgavene og forventningene er tydelige. Samtidig har jeg erfart at resultatene må kontrolleres, og at god kommunikasjon og tydelig ansvarsfordeling fortsatt er viktig når flere arbeider på samme prosjekt.

🟪 Det jeg ville gjort annerledes, er å sette av mer tid, også til at reviews og godkjenninger tar tid. Alt i alt har prosjektet gitt meg mange positive, praktiske erfaringer med å bruke KI-agenter i et utviklingsteam.

🟪 _Lest og godkjent av Thomas Rothe 13.12.2026._

**Christian Storum:**

🟧 Læringskurven har vært bratt, men definitivt mulig å gå. Dersom man har stått fast, har man hatt mulighet til å spørre partner, hjelpelærer eller KI selv. KI kan være god på å løse tekniske ting. Den er i en rivende utvikling, noe jeg virkelig har fått merke det siste halve året. Det er dermed ikke sagt at det skal brukes til alt, fordi jeg merker at det er lurt å bruke hjernen, som er det sterkeste verktøyet mennesket har. Så filosofien har vært å prøve å ikke bruke KI til alt, for å trene hjernen og holde den vedlike.

🟧 Det jeg derimot har lært, er at KI er et fantastisk verktøy som, brukt riktig, kan gi resultater jeg tidligere bare kunne drømme om. Dersom man prompter og instruerer det skikkelig, kan resultatet bli svært bra. Jeg har spesielt merket dette på designbiten, der første utkast fra KI på bildegenerering ofte har vært rimelig enkelt. Men etter hvert som instruksjonene har blitt bedre og tydeligere, har resultatet gått fra ganske dårlig til imponerende bra. Det fører meg til neste punkt: Utviklingen siden vi startet med denne oppgaven i høst, har vært enorm. Jo mer jeg har jobbet med oppgaven og KI, jo bedre har jeg blitt. For å løst sitere faglærer fra en forelesning: Noen ganger er den beste måten å lære seg et program på, rett og slett å bare arbeide med det.

🟧 Et par ting ville jeg gjort annerledes i dag, dersom jeg skulle startet på nytt. I begynnelsen brukte jeg ChatGPT til å forklare og til å bistå i prompting av Claude. Dette var dumt, fordi Claude er et mye sterkere LLM enn ChatGPT, så jeg tror arbeidsprosessen og resultatet kunne blitt enda bedre dersom jeg bare hadde arbeidet utelukkende med Claude. Nummer to: Jeg ville brukt bedre tid på å utvikle design og idé. Det som var imponerende da vi startet, og som ble brukt som utgangspunkt, er ikke like imponerende tre måneder senere. Dette er selvfølgelig blitt oppdatert underveis, men når det gjelder design og idéutvikling, tror jeg ting kunne vært enda bedre dersom vi hadde tatt oss mer tid til bestillinger og avklaringer i oppstartsfasen. Men det er jo lett å være etterpåklok. Min refleksjon er i alle fall at dersom jeg skulle startet på nytt, ville jeg lagt grunnmuren enda bedre, slik at arbeidet og prosessen senere hadde gått lettere, og resultatet blitt bedre. En ting jeg ville begynt med tidligere, er å bruke subagenter og flere terminaler mens jeg arbeidet. Bare det å få subagenter til å utvikle, mens hovedagenten sjekker arbeidet, reviderer og sender det tilbake før den viser meg resultatet, var det som virkelig gjorde forskjellen.

🟧 Jeg ville også brukt mer tid, med kortere økter over en lengre periode. Motoren i språkprogrammet er så kraftig at man etter to timers arbeid er ganske tom i topplokket. Utholdenhet og effektivitet er noe jeg føler jeg har utviklet gradvis ved å sitte og jobbe. I begynnelsen kunne man føle seg ganske hjelpeløs. Det kunne ta opptil 30 minutter bare å komme i gang med en arbeidsøkt, og etter 30 minutter til var man allerede utladet. Etter hvert som jeg har arbeidet, har det gått raskere å komme i gang, og utholdenheten, altså hvor lenge og hvor mye jeg kan få gjort, har blitt betydelig bedre.

🟧 Jeg er fornøyd med resultatet vi har laget, og jeg synes det er kjempebra. Men dersom jeg skulle gjort det igjen, hadde jeg arbeidet enda mer med det, slik at selve spillkjernen og spillereglene var enda bedre og tydeligere, og slik at det var flere byer, reisemuligheter, funksjoner og arbeid. Likevel, når jeg ser tilbake på de tidlige skissene, tenker jeg at helhetsresultatet er ganske bra, og noe vi som gruppe kan være stolte over.

---

## 8. Vedlegg (valgfritt)

- 🟦 **Repo:** https://github.com/IBE160-2026/G113-rothe-storum
- 🟦 **Planlegging:** `.docs/planning-artifacts/` (brief, PRD, UX, arkitektur, epics)
- 🟦 **Implementasjon:** `.docs/implementation-artifacts/` (specer, sprint-plan, sprint-status)
- 🟦 **Sesjonslogger:** `.logs/albion812/` og `.logs/thomas-rothe/`
- 🟩 `TODO`: skjermbilder av appen, og testrapporten fra playtesten (4.4).

---

## Kilder

🟩 `TODO`: fyll inn eksterne kilder som brukes i teksten, eller fjern seksjonen hvis dere ikke bruker noen. Format: APA 7. Henvisning i teksten: (Etternavn, år) eller (Organisasjon, år). Sorter alfabetisk. Ta bare med kilder som faktisk er brukt.

- 🟦 Etternavn, F. (år). *Tittel på artikkel eller rapport*. Utgiver eller nettsted. https://…
- 🟦 Organisasjon. (år, dag. måned). *Tittel på nettside*. https://…

🟦 Repoet er primærkilden vår. PR- og issue-numre i teksten (for eksempel #148) viser til https://github.com/IBE160-2026/G113-rothe-storum.

---

🟩 **Ordantall:** `TODO`. Målet er 3000–5000 ord.
