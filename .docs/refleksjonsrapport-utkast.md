# Refleksjonsrapport – Programmering med KI (UTKAST)

> **Fargekoding (midlertidig – fjernes før innlevering):** 🟦 fakta formulert av Claude (sjekkes) · 🟨 stikkord/eksempler fra Claude (råstoff) · 🟥 inneholder en vurdering formulert av Claude (skriv om eller fjern) · ⚠️ utdatert · 🟩 ikke skrevet ennå (`TODO`, spørsmål) · 🟧 Christians tekst · 🟪 Thomas sin tekst (godkjent av ham). Merket står først i hvert avsnitt eller punkt; underpunkter har samme farge som punktet over.

## 1. Gruppeinformasjon

🟦 **Gruppenavn:** G113 – Worldbound (IBE160-2026/G113-rothe-storum)

**Gruppemedlemmer:**

- 🟦 Thomas Rothe – throt0705@himolde.no
- 🟦 Christian Storum – christian.e.storum@himolde.no

🟩 **Dato:** 15.12.2026

---

## 2. Utviklingsprosessen

### 2.1 Oversikt over prosjektet

🟦 WORLDBOUND: NOMAD er et nettleserbasert reisespill for mobil. Spilleren starter i Bergen med €1 500 og 30 dager, reiser mellom byer og samler stempler i passet. Målet er å komme hjem i tide med nok stempler (PRD). Prosjektet hadde også et forskningsmål: å undersøke hvordan KI-agenter fungerer gjennom hele utviklingssyklusen, etter prinsippet «AI proposes, humans decide» (product brief).

🟧 Vi valgte dette prosjektet, fordi vi tenkte det kunne være kult å prøve å lage et spill inspirert av et klassisk reisespill fra slutten av 90-tallet. Vi tenkte at med dagens teknologi og verktøy, ville vi kunne lage bedre grafikk, og flyt i spillet. Vi valgte det også fordi at alle andre prosjekter vi så på, følte vi at det var et stort behov for en database, eller materiale vi ikke hadde tilgang til. Med valget av denne oppgaven, ville alt vi trengte være tilgjengelig på internett, og i vår egen fantasi.

### 2.2 Arbeidsmetodikk

**Oppgavefordeling.**

🟧 Vi fordelte oppgavene etter hvert som de oppstod, og etter veiledning fra Claude og BMAD-rammeverket. Etter et innledende møte der vi ble enig om prosjekt og retning, startet vi å utforske litt hver for oss, før vi slo det sammen til Product brief og etter hvert PRD når product brief var godkjent. Vi brainstormet, foreslo for hverandre, og staket ut en kurs. Etter det foreslo Claude og BMAD en fordeling, som vi ble enige om (#5, justert i #11). Etter hvert som vi nærmet oss fristen tok den som hadde overskudd unna oppgaver. Den andre var hele tiden involvert i prosessen, med reviews, tester, innspill og bidrag.

**Samarbeid og verktøy:**

🟧 Vi brukte Git og GitHub i tråd med faglærers krav. Dette fungerte bra med PR-er og issues. I tillegg har vi hatt jevnlig kommunikasjon over Teams med dialog, screenshots og instruksjoner fra Claude. Da slapp man å leite opp ting, og det som ble postet på Teams, var direkte kommunikasjon mellom oss. I tillegg har vi hatt videomøter over Teams, når det har vært viktige ting som måtte avklares, eller dersom vi har hatt misforståelser i kommunikasjonen. Det digitale samarbeidet har fungert utmerket.

**KI i prosessen:**

🟦 Claude Code (Opus 5.5) gjorde det meste av det praktiske arbeidet i BMAD-arbeidsflyten: planleggingsdokumenter, specer, kode, tester og tekniske reviews. Vi bestemte krav og prioriteringer, og godkjente og merget hver PR. Hver økt ble logget i `.logs/`. Ved frysen 13.12 hadde `main` 763 commits uten merge-commits (624 fra Christian og 132 fra Thomas) og 96 mergede PR-er.

🟧 **Hvordan det var å styre KI (Christian):** Regelen om eksplisitt ja ga god kontroll. KI er god på å oppsummere og vise de viktigste punktene. En gamechanger var tipset fra faglærer om å få KI til å lage visualiseringsmodeller i SVG-format av arbeidsprosessene vi holdt på med.

🟧 Jeg sjekker KI sitt arbeid etter beste evne. Når noe høres galt ut eller ser feil ut, må man gå det etter i sømmene. Hvis man ser på det store bildet, er det lett å vite når man skal stole på KI og når ikke. Dersom man er usikker, kan man alltids pause, grave litt dypere, eller be om en anbefaling eller brainstorming. Det var fint når KI satte begrensninger for hva som var realistisk å oppnå i forhold til tid og arbeidskapasitet tilgjengelig.

🟧 Noen ganger gikk det for fort, men da ble det også feil, eller ikke slik man hadde tenkt, slik at man måtte spole tilbake for å rette opp i feilene. Det førte til mye ekstra arbeid. Mot slutten var det viktigere å jobbe rolig og fornuftig, litt og litt, slik at ting satt med en gang.

🟧 Det hendte at jeg godkjente uten å forstå alt, når Claude ba meg gå gjennom stegene og så spørre om noe var uklart. Men etter hvert blir man bedre på å se over kode, sjekke tester og få KI til å forklare og utbrodere. Som alt annet er det en prosess. Man blir bedre til å styre KI etter hvert, gir den større oppgaver og mer frihet, samtidig som man beholder kontroll og har det overordnede å målet i sikte.

### 2.3 Teknologi og verktøy

- 🟦 **Kode:** React og TypeScript med Vite. Det er ingen backend: appen er statiske filer, spillreglene er en ren kjerne i `src/rules/`, innholdet ligger som JSON, og lagringen skjer i nettleseren (`localStorage`).
- 🟦 **KI-verktøy:** Claude Code (Opus 5.5) med BMAD-skills, blant annet for PRD, arkitektur, bygging og review.
- 🟦 **Testing og kodekvalitet:** Vitest, Testing Library, Playwright, ESLint og Prettier.
- 🟧 **Tidlig fase (før product brief):** Vi brukte ChatGPT til å utforske mulighetene før vi skrev product brief, og som teknisk hjelp, helt til vi fant ut at det var bedre å bare bruke Claude. Vi så videoer av Backpacker 2 på YouTube og søkte på Google etter nyere versjoner. Pitchen vår på 10 lysbilder fra september ligger i repoet (`imports/`).
- 🟦 **Valg av stakk:** Pitchen planla Python, Docker og Supabase. Faglærer anbefalte i stedet en enkel nettleserapp i TypeScript (6.10), og KI-agenten foreslo Vite, React og TypeScript i arkitekturen.
- 🟧 **Editor og KI-assistent:** Begge brukte VS Code. Thomas kjørte Claude Code i Terminal på Mac. Christian brukte Claude Code både i Terminal og i VS Code.
- 🟦 **Enheter vi testet på:** Mac, iPhone, Android og en Windows-PC. Firefox er ikke testet.
- 🟦 **Andre verktøy:** GitHub (CLI, Actions og Pages), Python-skript for tegningene, og Teams.

🟧 Vi godtok forslaget fordi det fulgte rådet fra faglærer, som mente stakken passet godt til det vi skulle lage.

### 2.4 Utviklingsfaser

**Fase 1: Planlegging (september – 19. november)**

- 🟦 **Product brief** (15.9), revidert 12.–13.10 etter tilbakemelding fra faglærer om konkrete regler, innholdsmengde og én primærspiller.
- 🟦 **PRD** (13.10), **UX** (Thomas skrev UX-spesifikasjonen for mobil) og **arkitektur, epics og sprint-plan** (13.11), med tidslinjen S0–S4 frem mot 15.12.
- 🟦 **Idémyldring om lagring** (16.11): KI anbefalte autolagring i kjernen, men vi la lagring i utvidelsen (Decision L).
- 🟦 **Viktige prompts** (ordrett fra loggene):

  1. 13.11, Christian (ordrett): «Ingen commit/push uten eksplisitt godkjenning». → arbeidsregelen for hele prosjektet.
  2. 13.11, Christian (ordrett): «Never claim that functionality has been tested unless the tests have actually been executed.» → loggene skiller mellom det som ble kjørt og det som ikke ble kjørt.
  3. 19.11, Christian (ordrett): «løse problemene med arkitekturen først». → arkitekturen rettet før code review av 1.2.

🟧 **Hvorfor promptene var viktige (Christian):** Commit-regelen og testregelen var rekkverk for å holde kontrollen. KI skulle ikke committe uten godkjenning, og ikke påstå at noe var testet uten at testene var kjørt. Arkitekturen måtte rettes først, fordi det var viktig å få den til å virke før vi reviewet koden.

🟧 **Hvordan jeg brukte KI i fase 1 (Christian):** Jeg startet med å sparre med ChatGPT om hva som var mulig å få til. Deretter brukte vi BMAD-skills for brief og PRD, som vi fylte ut sammen med Claude.

**Fase 2: Utvikling (16. november – 13. desember)**

- 🟦 **Arbeidsflyten per story:** `bmad-build` skrev en spec, koden kom med tester i samme PR, flere review-lag gikk gjennom den, og hvert funn ble ført som rettet, avvist eller utsatt. Til slutt reviewet det andre medlemmet.
- 🟦 **Sprintene:** S1 regelkjernen, S2 spillbart UI og S3 tester, tilgjengelighet og playtest. Avvik ble skrevet ned, blant annet en forlenget S0 og et sprint change proposal 25.11.
- 🟦 **Status 13.12:** Epic 1–3, 5 og 6 er ferdige, og i Epic 4 gjenstår repo-sjekken (4.5). Playtesten ble gjort digitalt med fem spillere (#138), og `v1.0-core` ble tagget 10.12. Av utvidelsen kom autosave og Work med, mens Nomad mode ble strøket. README-testen med en person utenfor gruppen førte til en ny README (#187).

🟧 **Hvordan jeg brukte KI i fase 2 (Christian):** En vanlig økt startet med at jeg ba Claude sjekke hva som var endret, hva som var gjort og hva som var neste steg. Det skjedde ofte gjennom `/bmad-build`, eller ved at Claude hentet opp neste story. Etter hvert som jeg fikk mer oversikt, kunne jeg sette i gang parallelle økter. Først var jeg begrenset av femtimersvinduet i Anthropic-abonnementet. Deretter nærmet jeg meg ukesgrensen, og da måtte jeg rett og slett krype til korset og oppgradere til Claude Ultra. Da begynte jeg å styre KI i flere retninger samtidig, og fremgangen gikk fortere, delvis fordi fristen nærmet seg.

🟧 Bruken ble mer effektiv underveis. Jeg ble bedre til å stille tydelige krav og til å styre KI-en. For eksempel skrev jeg «Første utkast er langt ifra bra nok» da quiz-tegningene kom tilbake (10.12), og ba om én design-subagent per tegning. Vi brukte KI til å utforske, designe, brainstorme, sjekke og utvikle. Refleksjonene og den endelige bestemmelsen av spillreglene lot vi ikke KI gjøre.

🟪 **Hvordan jeg brukte KI i fase 2 (Thomas):** I utviklingsfasen brukte jeg hovedsakelig Claude Code som støtte til programmering, utvikling av spillregler, testing og gjennomgang av kode. Jeg beskrev hva jeg ønsket å få til, og brukte KI til å utarbeide løsninger, gjennomføre tester og foreslå rettelser underveis. KI ble også brukt til å gjennomgå pull requests og skrive review-kommentarer på GitHub på mine vegne, men jeg fulgte opp resultatene og tok beslutningene om godkjenning og endringer.

---

## 3. Utfordringer og løsninger

### 3.1 Tekniske utfordringer

**Utfordring 1: Det høyeste målet i spillet kunne ikke nås** (12. desember, #148, #189)

- 🟦 **Problem:** Balansetesten med ekte spørsmål i alle åtte byene viste at tittelen «Worldbound» for 8 stempler aldri kunne nås. Det manglet €45.
- 🟦 **Løsning:** Worldbound ved 7 stempler. Bare tittelgrensen ble endret, ikke prisene eller reglene (#189).

🟧 Det var en tung beskjed å få, dagen før frysen. Hele verden falt bokstavelig talt sammen. Etter en kort tenkepause tenkte jeg at jeg bare måtte finne en løsning, og Claude og jeg begynte å brainstorme.

🟧 Først gikk vi for å heve betalingen per riktig svar. Men det ville forandre noen av de grunnleggende reglene, og veldig mye i spillet måtte gjøres om. Helgen før var jeg på tur med en som jobber i utenriksavdelingen i en nyhetsredaksjon, og hun sa ofte: «Hva om vi zoomer litt ut?» Det tenkte jeg også nå. Finnes det andre måter å løse dette på? Jeg foreslo å justere kravene til titlene i stedet, og ba Claude vurdere alternativene grundig med flere metoder.

🟧 Vurderingen viste at det å flytte tittelen var en akseptabel løsning, og jeg valgte den av tre grunner. Den første var enkelhet. Thomas hadde liten kapasitet og mange reviews som ventet, så store omskrivinger var ikke et alternativ. Da hadde jeg heller ikke fått gjennom de fire ekstra byene med spørsmål og tegninger, som jeg allerede hadde laget. Den andre var tid. Vi måtte nesten helt tilbake til grunnreglene, og det var ikke riktig tidspunkt å begynne å forandre på den koden. Den tredje var spilltilgjengelighet. Det ville være dumt om det bare fantes én måte å nå spillets høyeste mål på, og den nesten var umulig. Det hadde blitt skikkelig demotiverende for dem som skulle spille.

🟧 Det jeg lærte, er at KI ikke alltid har alle svarene. Noen ganger må man angripe ting fra flere vinkler, og den beste løsningen kom her fra et spørsmål, ikke fra KI.

**Utfordring 2: To PR-er som var riktige hver for seg, men ikke sammen** (8. desember, #146, #150)

- 🟦 **Problem:** Work-reglene (#146, Thomas) og autosave (#150, Christian) var grønne hver for seg. Testet sammen viste det seg at lagringen glemte hvilke spørsmål som var brukt, så spilleren kunne tjene penger på de samme svarene igjen.
- 🟦 **Løsning:** Lagringen ble rettet i #150 med 11 nye tester. Da det samme skjedde med #161, fant Thomas feilen selv ved å teste mot `main` før han godkjente.

🟧 Den første tanken var: Å nei, hva er galt? Er hele greia ødelagt? Begge PR-ene var jo grønne. Jeg måtte bare spørre Claude om hvordan vi kunne løse det.

🟧 Feilen lå i krysningen mellom min og Thomas sin kode, men det ble ingen sak av det. Vi fikk rettet det, sa sorry og gikk videre.

🟧 Etterpå ble vi nok mer nøyaktige, og vi avtalte å ta unna ting fortløpende, så det ikke skulle skje igjen. KI hjalp veldig mye akkurat her: Feilen ble funnet fordi Claude testet PR-ene sammen, ikke hver for seg.

### 3.2 Samarbeidsutfordringer

- 🟦 **Konflikter og kø:** feltet `last_updated` i `sprint-status.yaml` ga konflikter i nesten alle PR-er, så status endres nå bare på `main` etter merge (#104). PR-er bygget på hverandre, og merge-rekkefølgen måtte koordineres. Christians PR-er ventet median 14 timer på merge, og 29.11 ventet elleve PR-er på review.
- 🟪 **Thomas sin opplevelse** (egne svar i retrospektiven, #185): samarbeidet og kommunikasjonen med Christian fungerte godt. Det som var vanskelig, var tiden. Det å vente på den andres review og godkjenning bremset av og til fremdriften, selv om de kontrollene var viktige for kvaliteten.

🟧 **Christians opplevelse:** Det ble en del ventetid på review etter hvert, og det måtte mases og purres en del, men vi er to travle folk, så det er forståelig. I de tidlige fasene hadde jeg plutselig mange reviews å gjøre som jeg ikke var klar over. Dette bedret seg etter hvert som vi begynte å spørre Claude hva som sto utestående, eller kommuniserte direkte med hverandre gjennom Teams. Det var ikke alltid like lett å plukke opp beskjeder gjennom GitHub.

🟧 Fordelingen av arbeidet ble avklart mellom oss. Thomas har jobbet mye med spillreglene, som jeg synes var vanskelig. Mot slutten avklarte vi at den som hadde overskudd, tok mer. Hver gang jeg har stått fast eller trengt hjelp, har Thomas vært tilgjengelig.

🟧 Det er nok eksempler på at det gikk litt fort i svingene, for eksempel at PR-er ble merget uten gyldig godkjenning (#137, og en endring i PRD-en som kom etter godkjenningen i #181). Det var dumt, vi mistet litt oversikten. Heldigvis gikk det an å rette opp i etterkant, og det gjorde meg mer bevisst på hvordan jeg kjørte parallelle økter. Vi skjønte vel ikke helt hvordan prosessen foregikk før vi kom et stykke ut i prosjektet. I ettertid ble vi bedre på å sjekke om ting var klart, og at det ikke oppsto konflikter når vi merget.

🟧 Samarbeidet begynte rolig, kjørte seg litt fast i midten, og på slutten tok det av i en veldig positiv retning, der ting bare ble laget, testet, ordnet og fikset. Vi ble bedre til å sende hverandre oppdateringer om hva vi holdt på med, og hva som måtte gjøres. Kommunikasjon, som det så fint heter.

🟧 På en måte ble vi to prosjektledere som styrte mange KI-arbeidere. Det gikk bra, men det blir flere å forholde seg til. Reviewene Claude skrev fra Thomas' konto hadde en veldig direkte tone, og det var uvant før jeg skjønte at det var en KI-agent som hadde skrevet dem. Da fungerte det bra, og jeg brukte det selv.

🟧 De store beslutningene tok vi over telefon. Et eksempel er starten, da vi skulle bli enige om å dele prosjektet i en core- og en extended-del. Et annet er senere, da vi skulle meisle ut veien videre: hva vi skulle ha med, og hvordan vi skulle fullføre prosjektet. Det fungerte fint.

🟧 Hvis vi skulle gjort det igjen, ville jeg satt av bedre tid og blitt enige om faste check-ins eller møter, kanskje bare på ti minutter, slik at man vet hvor man står. Samtidig har vi gitt hverandre rom. Man skjønner når den andre har mye på gang utenom studiet, og at det da kanskje ikke er så lurt å mase om reviews og planlegge fremgang.

### 3.3 KI-spesifikke utfordringer

- 🟦 **Review-funn som ikke holdt:** I Story 1.2 ble 18 av 33 funn forkastet, i 1.4 ble 14 av 27 avvist, og i stempelkomponenten 12 av 23 etter at Christian spurte «sikker?».
- 🟦 **Faktafeil:** 8 av 24 fakta i Story 2.2 ble endret etter faktasjekk med websøk.
- 🟦 **Gatetegningene (#106, #112):** KIs første versjon ble avvist og laget på nytt over fem runder. Feil KI ikke så selv: Roma «ligner for mye på Paris», og Sydney «kunne vært hvor som helst».

🟧 **Hva vi lærte (Christian):** Funnene fra KI ble undersøkt og sjekket. Hvis et funn ikke ga mening, var det lett å rette opp i.

🟧 Da Claude gikk for fort, var det jeg som oppdaget det og ba om at det ble rettet: Claude hadde skrevet at Thomas tok en beslutning som var gruppens, og lagt inn et playtest-mål med en grense den selv hadde funnet på. Tilliten min til Claude er fortsatt veldig høy, men etter hvert ble jeg bedre til å sette i gang subagenter, slik at de kunne sjekke hverandres arbeid.

🟧 Jeg synes det var viktig at faktaene stemte. Egne KI-agenter sjekket hverandre, så det var lett å styre KI-en i riktig retning.

🟧 Av tegningene lærte jeg at man må være nøye i beskrivelsene, og ikke alltid være fornøyd med første utkast. Etter hvert ble jeg bedre til å se om et bilde kunne fungere eller ikke, og satset på å finne flere alternativer.

🟧 Det vanskeligste var definitivt bildedesignene. Det tok mye lenger tid enn jeg forventet: De første åtte bildene tok rundt åtte timer. Det gikk fortere etter hvert, da jeg fant oppskriften. På et tidspunkt hadde jeg seks terminaler med Claude-agenter oppe, og tre av dem hadde tre underagenter hver. Det vil si 15 agenter i sving samtidig, selv om ikke alle arbeidet. Da røk plutselig internett. Jeg vet ikke om det var tilfeldig eller ikke.

---

## 4. Kritisk vurdering av KI sin påvirkning

### 4.1 Fordeler med KI-assistanse

**Effektivitet og produktivitet:**

🟦 Ved frysen 13.12 hadde prosjektet rundt 930 enhetstester og 66 e2e-tester, i tillegg til commit- og PR-tallene i 2.2.

🟧 KI er ekstremt effektivt. En bekjent omtaler det som superkrefter. Koden gikk mye fortere. Det begynte rolig, men etter hvert som jeg forsto hvordan jeg skulle bruke det, gikk det unna i et forrykende tempo. Faktasjekken gikk veldig fort, og resultatet ble lagt fram ryddig for kontroll. Tegningene gikk ekstremt fort. De første utkastene kom alt for fort og var ikke gode nok, og deretter brukte KI lengre tid (se 3.3). Likevel er det en brøkdel av tiden vi ellers ville brukt. For ikke å snakke om at vi verken har evnene eller kunnskapen til å lage tegningene som KI-agentene laget.

🟧 Det som tok tid, var å sjekke det KI hadde gjort og lese lange beskrivelser. Etter hvert ble jeg bedre til å be KI oppsummere det viktigste fra mye tekst og lage modeller som visualiserte det.

**Læring og forståelse:**

🟧 Jeg forstår mer av hvordan en app er bygget opp og hvordan GitHub fungerer. Det jeg har lært mest av, er kanskje BMAD-rammeverket. Det er laget av utviklere, og man følger det steg for steg. Gjennom det lærte jeg hvordan man kan få forskjellige KI-agenter til å gjøre forskjellige jobber. Mens jeg sitter her og reflekterer, ser jeg at dette egentlig var det som sto i emnebeskrivelsen: at vi skulle lære å bruke KI i forskjellige roller i et utviklingsprosjekt.

🟧 Docker var med i pitchen etter forslag fra meg, fordi vi hadde fått beskjed om at vi trengte Docker i faget. Den ble omtalt som sandkassen vår, et sted der vi tester om ting fungerer. Den endelige stakken ble valgt etter råd fra faglærer, som mente den passet til det vi skulle lage (se 2.3). Hvordan Docker henger sammen med resten, skjønner jeg fortsatt ikke helt.

**Kvalitet på koden:**

🟧 Jeg tror ikke koden hadde vært like ryddig uten KI. Jeg prøvde å skrive JavaScript på lærerskolen i 2010. Satte man ett tegn feil, krasjet hele siden. I dag skriver KI, tester og fikser, og resultatet ser meget ryddig ut.

🟦 Review-lagene fant ekte feil før merge, blant annet det doble steget tilbake i nettleserhistorikken og låsen i reisen i #146 (se 3.1, utfordring 2).

🟧 Flere ganger var det godt at noen fanget opp feil. Når noe har sett rart ut eller ikke fungert, har vi kunnet dykke ned i det. Vi har fått KI til å undersøke og komme med forslag til ulike løsninger, og så sett etterpå om det virker.

### 4.2 Begrensninger og ulemper

**Kvalitet og pålitelighet:**

🟦 Omtrent halvparten av review-funnene fra KI ble avvist i flere runder. Flere av de viktigste feilene ble funnet av et menneske, ikke av KI-reviewen. Eksempler er juks i quizen i 5.1-specen, at Call home kunne vinne spillet, og to overdrevne race-funn (#73) (se 3.3).

🟧 Man må alltid ha et menneske til å se over.

**Avhengighet og forståelse:**

🟧 Jeg ble definitivt avhengig av KI. Jeg ble bedre til å kjøre kommandoer etter hvert, men KI gjorde absolutt en stor del av jobben. Når jeg ikke skjønte noe, spurte jeg KI, og den er god til å forklare og veilede. Da jeg skulle teste brukervennligheten, måtte jeg plutselig inn i Docker. Docker hadde logget seg ut, men var koblet riktig, så det løste seg.

**Kreativitet og problemløsning:**

🟧 KI gjorde meg mer kreativ, fordi den åpnet nye muligheter. Den laget utkast og kom med gode forslag når jeg ba om det.

🟦 Samtidig var det ofte vi som styrte retningen. Reisekoden fra KI ble avvist, og hele bynavnet erstattet «CPH». Gatetegningene fikk byenes kjente gater, fordi «brukerne måtte få en følelse av at de var i den byen de faktisk var i» (Christian, spec-gh-106).

### 4.3 Sammenligning: Med og uten KI

🟧 Uten KI hadde vi klart veldig lite av omfanget. Spørsmålene til quizen, faktaene og severdighetene kunne vi laget selv, men det hadde tatt lang tid. Det som hadde vært lettere uten KI, er å lese og sjekke. Uten KI hadde det vært mindre tekst å gå gjennom (se 4.1). Sluttresultatet hadde blitt mye, mye dårligere uten KI.

### 4.4 Samlet vurdering

🟧 KI var netto positivt for prosjektet, fordi det var motoren som dro hele prosjektet fremover. Vi bare styrte det. Den viktigste lærdommen er å bruke KI i en tydelig rolle, som utvikleragent i utviklingen.

---

## 5. Etiske implikasjoner

### 5.1 Ansvar og eierskap

- 🟦 **Fra addendumet til briefen:** gruppen har ansvaret for koden, kvaliteten, testene, innholdet og valgene, uansett hvor mye KI har bidratt.
- 🟦 **Opphavsrett:** hvert foto og hver severdighet har kilde, forfatter og lisens, og README krediterer innhold og bilder. Gatetegningene er tegnet etter fotografier fra Wikimedia Commons, og lisensen følger fotoet.

🟧 KI har skrevet koden på bestilling fra oss. Koden er vår, og den tilhører hele gruppen. Thomas og jeg står ansvarlige hvis noe er feil, for da har vi ikke testet eller sett over skikkelig.

### 5.2 Transparens

- 🟦 **Eksempler:** sesjonslogger for hver økt, «Co-Authored-By: Claude» på commits, KI-styring i PR-beskrivelsene og kontaktark for hver runde med gatetegninger (#112).
- 🟪 **Fakta om 7.4 (Thomas):** refleksjonene kommer fra Thomas (svarene i retrospektiven #185 og avklaringer 13.12). Claude Code ordnet og plasserte dem, rettet språket og koblet dem til PR- og issue-numre fra GitHub. Thomas har lest og godkjent teksten 13.12.2026. Det samme gjelder Thomas sitt avsnitt i 3.2.

🟧 **Hvordan KI er brukt i rapporten (Christian):** Rapporten var relativt omfattende. Først prøvde jeg å få Claude til å svare på den, men i siste forelesning sa faglærer at det var våre egne refleksjoner han var ute etter. I starten gikk utfyllingen trått og tungt. Det løsnet da jeg samarbeidet med Claude. Den minnet meg på ting vi hadde gjort, satte spørsmålene i kontekst og utdypet dem, og deretter stilte den spørsmål som jeg svarte på. Det fungerte veldig bra.

🟧 Hvis vi ikke hadde vært åpne om KI-bruken, hadde faglærer og sensor skjønt det. Vi hadde neppe strøket på grunn av det, men svarene ville ikke vært like relevante, og det ville trukket karakteren ned i stedet for opp. Jeg føler vi har landet på et godt sted. Brukt riktig er KI et fantastisk hjelpemiddel.

### 5.3 Påvirkning på læring og kompetanse

🟧 Jeg har ikke trent på å skrive kode i det hele tatt.

### 5.4 Arbeidsmarkedet

🟧 Det som blir viktig, er å ha nok teknisk innsikt til å bruke mulighetene KI gir, innenfor trygge rammer. Det kan gi oss superkrefter når oppgavene er tidkrevende. Jeg tror de fleste repetitive oppgaver kan automatiseres.

### 5.5 Datasikkerhet og personvern

🟦 Ingen hemmeligheter ligger i repoet, appen lagrer bare lokalt i nettleseren, og playtesten brukte P1–P5 i stedet for navn.

🟧 Vi prøvde å sette opp begrensninger i starten. I begynnelsen var jeg skeptisk til å slippe KI til på maskinen, men bekymringen ble mindre etter hvert. Jeg er usikker på når jeg ga tilgang til alle filstiene på maskinen. KI har også fått personlig informasjon som navn og e-post. Det er litt skremmende når den sier «slik jeg kjenner deg, tror jeg du ville svart …».

---

## 6. Teknologiske implikasjoner

### 6.1 Kodekvalitet og vedlikehold

🟧 Jeg tror det er lett å vedlikeholde, fordi alt ligger tilgjengelig i repoet.

### 6.2 Standarder og beste praksis

🟧 Forslag fra KI må alltid sjekkes av et menneske. Det fungerte best når KI først viste hva den ville gjøre, og vi godkjente før noe ble endret.

### 6.3 Fremtidig utvikling

🟧 KI bør brukes i en tydelig rolle og under oppsyn, ikke slippes løs ukritisk. Ferdigheten som blir viktigere, er å ha nok teknisk innsikt til å bruke mulighetene trygt.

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

- 🟦 **Skjermbilder av applikasjonen:** kartet i Bergen, ankomstkortet i København og «Day complete» med det første stempelet og albumbildet.

  ![Tre mobilskjermer fra Worldbound: kartet i Bergen, ankomstkortet i København og Day complete med stempelet og det første albumbildet](readme/worldbound-screens.png)
- 🟦 **GitHub-repository:** https://github.com/IBE160-2026/G113-rothe-storum. PR- og issue-numre i teksten (for eksempel #148) viser hit.
- 🟦 **Annen relevant dokumentasjon:**

  - testrapporten fra playtesten: `.docs/test-report/playtest-report.md`;
  - planlegging: `.docs/planning-artifacts/`, og implementasjon: `.docs/implementation-artifacts/`;
  - sesjonslogger: `.logs/albion812/` og `.logs/thomas-rothe/`.

---

🟩 **Ordantall:** `TODO`. Målet er 3000–5000 ord.
