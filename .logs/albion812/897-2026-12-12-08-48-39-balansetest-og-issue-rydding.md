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
