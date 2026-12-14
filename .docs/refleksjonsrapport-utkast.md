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

🟦 Claude Code (Opus 5.5) gjorde det meste av det praktiske arbeidet i BMAD-arbeidsflyten: planleggingsdokumenter, specer, kode, tester og tekniske reviews. Vi bestemte krav, systemvalg og prioriteringer, og godkjente og merget hver PR. Reglene sto i `CLAUDE.md`: KI skulle ikke dikte opp historikk eller påstå at noe var testet uten å ha kjørt testen, og skulle ha et eksplisitt «ja» før den skrev filer, committet eller pushet. Hver økt ble logget i `.logs/` (ca. 135 logger), og åpne punkter ble ført som GitHub-issues. Ved frysen 13.12 har `main` 763 commits uten merge-commits (624 fra Christian og 132 fra Thomas) og 96 mergede PR-er.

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

**Fase 2: Utvikling (16. november – 13. desember)**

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
- 🟦 **Status 13. desember:** Epic 1–3, 5 og 6 er ferdige. I Epic 4 gjenstår repo-sjekken (4.5). Playtesten ble gjort digitalt 2. desember med fem spillere (#138). `v1.0-core` ble tagget 10. desember, og Work (batch 1 og 2) og kartet ble merget 10.–12. desember. Utvidelsen (S4) ble delvis gjennomført: autosave og Work kom med, mens Nomad mode (6.2) ble strøket. README-testen med en person utenfor gruppen (12. desember) viste at README manglet steg, og README ble skrevet om (#187). Siste merge før frysen var 13. desember.

🟧 **Hvordan jeg brukte KI i fase 2 (Christian):** En vanlig økt startet med at jeg ba Claude sjekke hva som var endret, hva som var gjort og hva som var neste steg. Det skjedde ofte gjennom `/bmad-build`, eller ved at Claude hentet opp neste story. Etter hvert som jeg fikk mer oversikt, kunne jeg sette i gang parallelle økter. Først var jeg begrenset av femtimersvinduet i Anthropic-abonnementet. Deretter nærmet jeg meg ukesgrensen, og da måtte jeg rett og slett krype til korset og oppgradere til Claude Ultra. Da begynte jeg å styre KI i flere retninger samtidig, og fremgangen gikk fortere, delvis fordi fristen nærmet seg.

🟧 Bruken ble mer effektiv underveis. Jeg ble bedre til å stille tydelige krav og til å styre KI-en. For eksempel skrev jeg «Første utkast er langt ifra bra nok» da quiz-tegningene kom tilbake (10.12), og ba om én design-subagent per tegning. Vi brukte KI til å utforske, designe, brainstorme, sjekke og utvikle. Refleksjonene og den endelige bestemmelsen av spillreglene lot vi ikke KI gjøre.

🟪 **Hvordan jeg brukte KI i fase 2 (Thomas):** I utviklingsfasen brukte jeg hovedsakelig Claude Code som støtte til programmering, utvikling av spillregler, testing og gjennomgang av kode. Jeg beskrev hva jeg ønsket å få til, og brukte KI til å utarbeide løsninger, gjennomføre tester og foreslå rettelser underveis. KI ble også brukt til å gjennomgå pull requests og skrive review-kommentarer på GitHub på mine vegne, men jeg fulgte opp resultatene og tok beslutningene om godkjenning og endringer.

---

## 3. Utfordringer og løsninger

### 3.1 Tekniske utfordringer

**Utfordring 1: Det høyeste målet i spillet kunne ikke nås** (12. desember, #148, #189)

- 🟦 **Problem:** Balansetesten med ekte spørsmål i alle åtte byene viste at tittelen «Worldbound» for 8 stempler aldri kunne nås med €24 per riktig svar. Det manglet €45.
- 🟦 **Løsning:** Worldbound ved 7 stempler (5 Tourist, 6 Globetrotter, 7–8 Worldbound). Bare tittelgrensen ble endret, ikke prisene eller reglene. Thomas godkjente, og endringen ble merget 12.12 (#189).

🟧 Det var en tung beskjed å få, dagen før frysen. Hele verden falt bokstavelig talt sammen. Etter en kort tenkepause tenkte jeg at jeg bare måtte finne en løsning, og Claude og jeg begynte å brainstorme.

🟧 Først gikk vi for å heve betalingen per riktig svar. Men det ville forandre noen av de grunnleggende reglene, og veldig mye i spillet måtte gjøres om. Helgen før var jeg på tur med en som jobber i utenriksavdelingen i en nyhetsredaksjon, og hun sa ofte: «Hva om vi zoomer litt ut?» Det tenkte jeg også nå. Finnes det andre måter å løse dette på? Jeg foreslo å justere kravene til titlene i stedet, og ba Claude vurdere alternativene grundig med flere metoder.

🟧 Vurderingen viste at det å flytte tittelen var en akseptabel løsning, og jeg valgte den av tre grunner. Den første var enkelhet. Thomas hadde liten kapasitet og mange reviews som ventet, så store omskrivinger var ikke et alternativ. Da hadde jeg heller ikke fått gjennom de fire ekstra byene med spørsmål og tegninger, som jeg allerede hadde laget. Den andre var tid. Vi måtte nesten helt tilbake til grunnreglene, og det var ikke riktig tidspunkt å begynne å forandre på den koden. Den tredje var spilltilgjengelighet. Det ville være dumt om det bare fantes én måte å nå spillets høyeste mål på, og den nesten var umulig. Det hadde blitt skikkelig demotiverende for dem som skulle spille.

🟧 Det jeg lærte, er at KI ikke alltid har alle svarene. Noen ganger må man angripe ting fra flere vinkler, og den beste løsningen kom her fra et spørsmål, ikke fra KI.

**Utfordring 2: To PR-er som var riktige hver for seg, men ikke sammen** (8. desember, #146, #150)

- 🟦 **Problem:** Work-reglene (#146, Thomas) og autosave (#150, Christian) var begge grønne i CI. Da Claude sjekket dem sammen i reviewen av #146, viste det seg at lagringen fjernet listen over brukte spørsmål. Etter en reload kunne spilleren tjene penger på de samme svarene igjen, og det bryter FR-16.
- 🟦 **Løsning:** Lagringen ble rettet i #150 med 11 nye tester. Da det samme skjedde igjen med #161 (10.–11.12), fant Thomas feilen selv ved å merge lokalt mot `main` før han godkjente.

🟧 Den første tanken var: Å nei, hva er galt? Er hele greia ødelagt? Begge PR-ene var jo grønne. Jeg måtte bare spørre Claude om hvordan vi kunne løse det.

🟧 Feilen lå i krysningen mellom min og Thomas sin kode, men det ble ingen sak av det. Vi fikk rettet det, sa sorry og gikk videre.

🟧 Etterpå ble vi nok mer nøyaktige, og vi avtalte å ta unna ting fortløpende, så det ikke skulle skje igjen. KI hjalp veldig mye akkurat her: Feilen ble funnet fordi Claude testet PR-ene sammen, ikke hver for seg.

### 3.2 Samarbeidsutfordringer

- 🟦 **Konflikter i `sprint-status.yaml`:** feltet `last_updated` ga konflikter i nesten alle PR-er. Løsningen var at status bare endres på `main` etter merge (#104, #108).
- 🟦 **Avhengigheter mellom PR-er:** PR-er bygget på hverandre (#91 → #105, #95), og merge-rekkefølgen måtte koordineres (#108 → #111 → #101).
- 🟦 **Review-køen:** Christians PR-er ventet median 14 timer fra de ble åpnet til de ble merget, og den lengste ventet 104 timer. 29. november ventet elleve PR-er med grønn CI på review eller merge.
- 🟪 **Thomas sin opplevelse** (egne svar i retrospektiven, #185): samarbeidet og kommunikasjonen med Christian fungerte godt. Det som var vanskelig, var tiden. Det å vente på den andres review og godkjenning bremset av og til fremdriften, selv om de kontrollene var viktige for kvaliteten.

🟧 **Christians opplevelse:** Det ble en del ventetid på review etter hvert, og det måtte mases og purres en del, men vi er to travle folk, så det er forståelig. I de tidlige fasene hadde jeg plutselig mange reviews å gjøre som jeg ikke var klar over. Dette bedret seg etter hvert som vi begynte å spørre Claude hva som sto utestående, eller kommuniserte direkte med hverandre gjennom Teams. Det var ikke alltid like lett å plukke opp beskjeder gjennom GitHub.

🟧 Fordelingen av arbeidet ble avklart mellom oss. Thomas har jobbet mye med spillreglene, som jeg synes var vanskelig. Mot slutten avklarte vi at den som hadde overskudd, tok mer. Hver gang jeg har stått fast eller trengt hjelp, har Thomas vært tilgjengelig.

🟧 Det er nok eksempler på at det gikk litt fort i svingene, for eksempel at PR-er ble merget uten gyldig godkjenning (#137, og en endring i PRD-en som kom etter godkjenningen i #181). Det var dumt, vi mistet litt oversikten. Heldigvis gikk det an å rette opp i etterkant, og det gjorde meg mer bevisst på hvordan jeg kjørte parallelle økter. Vi skjønte vel ikke helt hvordan prosessen foregikk før vi kom et stykke ut i prosjektet. I ettertid ble vi bedre på å sjekke om ting var klart, og at det ikke oppsto konflikter når vi merget.

🟧 Samarbeidet begynte rolig, kjørte seg litt fast i midten, og på slutten tok det av i en veldig positiv retning, der ting bare ble laget, testet, ordnet og fikset. Vi ble bedre til å sende hverandre oppdateringer om hva vi holdt på med, og hva som måtte gjøres. Kommunikasjon, som det så fint heter.

🟧 På en måte ble vi to prosjektledere som styrte mange KI-arbeidere. Det gikk bra, men det blir flere å forholde seg til. Reviewene Claude skrev fra Thomas' konto hadde en veldig direkte tone, og det var uvant før jeg skjønte at det var en KI-agent som hadde skrevet dem. Da fungerte det bra, og jeg brukte det selv.

🟧 De store beslutningene tok vi over telefon. Et eksempel er starten, da vi skulle bli enige om å dele prosjektet i en core- og en extended-del. Et annet er senere, da vi skulle meisle ut veien videre: hva vi skulle ha med, og hvordan vi skulle fullføre prosjektet. Det fungerte fint.

🟧 Hvis vi skulle gjort det igjen, ville jeg satt av bedre tid og blitt enige om faste check-ins eller møter, kanskje bare på ti minutter, slik at man vet hvor man står. Samtidig har vi gitt hverandre rom. Man skjønner når den andre har mye på gang utenom studiet, og at det da kanskje ikke er så lurt å mase om reviews og planlegge fremgang.

### 3.3 KI-spesifikke utfordringer

- 🟦 **Review-funn fra KI som ikke holdt:**

  - Story 1.2: 33 funn, og 18 ble forkastet med begrunnelse;
  - Story 1.4: 27 funn, og 14 ble avvist;
  - stempelkomponenten: 12 av 23 funn ble avvist etter at Christian spurte «sikker?»;
  - 29. november påsto et review-lag at e2e-jobben aldri hadde kjørt i CI. Den hadde kjørt, og 33 av 33 tester besto.
- 🟦 **KI-en som gikk for fort:** Claude skrev at Thomas hadde tatt en beslutning som var gruppens, og la inn et playtest-mål med en grense Claude hadde funnet på. Christian rettet det.
- 🟦 **Faktafeil i innhold:** i Story 2.2 ble 8 av 24 fakta endret etter faktasjekken med websøk, blant dem London, Tivoli, Topkapı og Senso-ji.
- 🟦 **Gatetegningene (#106, #112):** Christian avviste KIs første versjon. Tegningene ble laget på nytt over fem runder med review-subagenter og rettelser by for by. Feil KI ikke så selv: Roma «ligner for mye på Paris», Sydney «kunne vært hvor som helst», og en fold gikk gjennom halvmånen i det tyrkiske flagget.

🟧 **Hva vi lærte (Christian):** Funnene fra KI ble undersøkt og sjekket. Hvis et funn ikke ga mening, var det lett å rette opp i.

🟧 Da Claude gikk for fort, var det jeg som oppdaget det og ba om at det ble rettet: Claude hadde skrevet at Thomas tok en beslutning som var gruppens, og lagt inn et playtest-mål med en grense den selv hadde funnet på. Tilliten min til Claude er fortsatt veldig høy, men etter hvert ble jeg bedre til å sette i gang subagenter, slik at de kunne sjekke hverandres arbeid.

🟧 Jeg synes det var viktig at faktaene stemte. Egne KI-agenter sjekket hverandre, så det var lett å styre KI-en i riktig retning.

🟧 Av tegningene lærte jeg at man må være nøye i beskrivelsene, og ikke alltid være fornøyd med første utkast. Etter hvert ble jeg bedre til å se om et bilde kunne fungere eller ikke, og satset på å finne flere alternativer.

🟧 Det vanskeligste var definitivt bildedesignene. Det tok mye lenger tid enn jeg forventet: De første åtte bildene tok rundt åtte timer. Det gikk fortere etter hvert, da jeg fant oppskriften. På et tidspunkt hadde jeg seks terminaler med Claude-agenter oppe, og tre av dem hadde tre underagenter hver. Det vil si 15 agenter i sving samtidig, selv om ikke alle arbeidet. Da røk plutselig internett. Jeg vet ikke om det var tilfeldig eller ikke.

---

## 4. Kritisk vurdering av KI sin påvirkning

> 🟨 Stikkord fra repoet → **dere skriver vurderingen.**

### 4.1 Fordeler med KI-assistanse

**Effektivitet og produktivitet:**

🟦 Ved frysen 13.12 hadde prosjektet rundt 930 enhetstester og 66 e2e-tester, i tillegg til commit- og PR-tallene i 2.2.

🟧 KI er ekstremt effektivt. En bekjent omtaler det som superkrefter. Koden gikk mye fortere. Det begynte rolig, men etter hvert som jeg forsto hvordan jeg skulle bruke det, gikk det unna i et forrykende tempo. Faktasjekken gikk veldig fort, og resultatet ble lagt fram ryddig for kontroll. Tegningene gikk ekstremt fort. De første utkastene kom alt for fort og var ikke gode nok, og deretter brukte KI lengre tid (se 3.3). Likevel er det en brøkdel av tiden vi ellers ville brukt. For ikke å snakke om at vi verken har evnene eller kunnskapen til å lage tegningene som KI-agentene laget.

🟧 Det som tok tid, var å sjekke det KI hadde gjort og lese lange beskrivelser. Etter hvert ble jeg bedre til å be KI oppsummere det viktigste fra mye tekst og lage modeller som visualiserte det.

**Læring og forståelse:**

🟧 Jeg forstår mer av hvordan en app er bygget opp og hvordan GitHub fungerer. Det jeg har lært mest av, er kanskje BMAD-rammeverket. Det er laget av utviklere, og man følger det steg for steg. Gjennom det lærte jeg hvordan man kan få forskjellige KI-agenter til å gjøre forskjellige jobber. Mens jeg sitter her og reflekterer, ser jeg at dette egentlig var det som sto i emnebeskrivelsen: at vi skulle lære å bruke KI i forskjellige roller i et utviklingsprosjekt.

🟧 Jeg skjønner ikke helt valget av stack, eller hvordan Docker fungerer. Docker var en del av malen vi startet fra, og ble omtalt som sandkassen vår, et sted der vi tester om ting fungerer. Jeg skjønner fortsatt ikke hvordan det henger sammen.

**Kvalitet på koden:**

🟧 Jeg tror ikke koden hadde vært like ryddig uten KI. Jeg prøvde å skrive JavaScript på lærerskolen i 2010. Satte man ett tegn feil, krasjet hele siden. I dag skriver KI, tester og fikser, og resultatet ser meget ryddig ut.

🟦 Review-lagene fant ekte feil før merge, blant annet det doble steget tilbake i nettleserhistorikken og låsen i reisen i #146 (se 3.1, utfordring 2).

🟧 Flere ganger var det godt at noen fanget opp feil. Når noe har sett rart ut eller ikke fungert, har vi kunnet dykke ned i det. Vi har fått KI til å undersøke og komme med forslag til ulike løsninger, og så sett etterpå om det virker.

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

🟧 Uten KI hadde vi klart veldig lite av omfanget. Spørsmålene til quizen, faktaene og severdighetene kunne vi laget selv, men det hadde tatt lang tid. Det som hadde vært lettere uten KI, er å lese og sjekke. Uten KI hadde det vært mindre tekst å gå gjennom (se 4.1). Sluttresultatet hadde blitt mye, mye dårligere uten KI.

### 4.4 Samlet vurdering

🟧 KI var netto positivt for prosjektet, fordi det var motoren som dro hele prosjektet fremover. Vi bare styrte det. Den viktigste lærdommen er å bruke KI i en tydelig rolle, som utvikleragent i utviklingen.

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

🟧 **Christian:**

1. **Subagenter som sjekker hverandre.** Det viktigste jeg tar med meg er å la subagenter utvikle og hovedagenten sjekke, før jeg ser resultatet (se 7.4).
2. **Be KI vise forslaget før den endrer noe.** Claude viser forslaget og venter på et «ja» før den skriver eller committer.
3. **Ikke vær fornøyd med første utkast.** Resultatet blir bare så godt som beskrivelsen (se 3.3).
4. **Parallelle økter trenger hvert sitt rom.** Hver økt må ha sin egen arbeidsmappe, ellers går de i beina på hverandre.
5. **Lær ved å gjøre.** Den beste måten å lære et program på, er å arbeide med det (se 7.4).

### 7.2 Hva ville dere gjort annerledes?

- 🟧 **Tidligere bygging:** Vi skulle begynt å bygge tidligere, slik at vi kunne bygget nøyere og hatt mer tid til testing. Noe vi ville endret etter testingen, kom for sent. Et eksempel er nettadressen: med bedre tid kunne den vært bare «Worldbound» eller «Nomad», hvis domenet var ledig, i stedet for ibe160-2026.github.io/G113-rothe-storum.
- 🟧 **Bruk av KI:** Bruke subagenter og flere terminaler fra start (se 7.4).
- 🟧 **Oversikt og organisering:** Skaffe oversikt over hva som gjensto, og hvordan, mye tidligere. Den fikk jeg først da faglærer tipset om å lage SVG-er av prosessen. Vi skulle også tatt unna reviews fortløpende, så de ikke hopet seg opp.

### 7.3 Anbefalinger

🟧 **Christian:**

- **Råd om effektiv bruk:** Få installasjonen på plass tidlig, og hold tritt med forelesningene. Ha Claude og VS Code åpne i forelesningen, så du kan gjøre det samme mens faglærer viser, og gjør lab-øvelsene i læreverket. Skaff deg en ekstra skjerm tidlig.
- **Fallgruver:** Ikke la KI hamre gjennom opplegget ukritisk, og ta pauser underveis. Ikke bruk en mindre kraftig språkmodell til å prompte Claude.
- **Beste praksis:** Lag SVG-tegninger av prosessen, fremgangen, forklaringer og forbedringer. Be Claude lage utkast den kan presentere, og jobb videre med idéene i flere runder. Bruk BMAD-verktøyene walkthrough og brainstorming, og agenter som angriper problemet fra flere vinkler.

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
