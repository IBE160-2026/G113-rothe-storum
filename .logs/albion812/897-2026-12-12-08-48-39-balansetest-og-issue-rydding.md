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
