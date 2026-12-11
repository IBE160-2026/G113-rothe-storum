# Release-sjekkliste etter #143

## 2026-12-10 kl. 09:39 — Albion812

### Oppgave
Brukeren leste spec-en for story 5.1, sjekket status på #143 og #146, og ba om å få rettet det Thomas ba om i oppsummeringen sin på #146 (9.12): tabellen i #169 og avsnittet «Avhengighet til 5.1» i #150.

### Plan
- Lese `.docs/implementation-artifacts/spec-5-1-shift-and-question-sequence-rules.md` og oppsummere den.
- Sjekke #143 og #146 med `gh`, inkludert reviews, kommentarer og om `v1.0-core` er tagget.
- Vise forslag til endringer i `release-v1.0-core.md` og PR-tekstene i #169 og #150. Brukeren godkjente alle tre.
- Gjøre fil-endringen i et midlertidig git-worktree, ikke i hovedmappen.

### Resultat
- **Status 10.12:**
  - #143 er merget (`054c971`, 9.12).
  - #146 er godkjent og har grønn CI, men holdes åpen til `v1.0-core` er tagget. Taggen finnes ikke ennå.
  - #150, #152, #153, #159 og #169 er godkjent av Thomas.
  - #150 ble prøveintegrert på `2e14eb9`, men godkjent på `53662ef`, som er en merge av `main`.
- **Beslutning om spørsmål om severdigheter (Christian):** tanken var at quizen skulle ha minst ett spørsmål om det spilleren opplevde ved severdighetene. Slik det er nå, har hver by 2 spørsmål med `sightId` (FR-16), men ingenting sikrer at spilleren har besøkt akkurat den severdigheten, eller at spørsmålet havner i første skift. Det er bare innholdsrekkefølgen som avgjør det. Vi vurderte tre muligheter: A (tekst i 5.3), B (en schema-regel om plassering) og C (spørsmål ut fra albumet). Beslutning: **ingen endring, det står som det er.**
- **`release-v1.0-core.md`:** committet som `0e3ac36` og pushet til `release-v1.0-core` (#169).
  - Dato og `main` er oppdatert.
  - Review-kolonnen viser at alle fire PR-ene er godkjent. For #150 står det at godkjent head er `53662ef`, og at CI må kjøres på nytt før merge.
  - #143 er flyttet fra «stays out» til en egen avviksnote: bare dokumentasjon, så bygget er uendret.
  - Merge-rekkefølgen etter taggen er nå #146 → #161 → #168.
- **PR-teksten i #169:** oppdatert. Alle PR-ene er godkjent, og #143 er nevnt som merget før taggen.
- **PR-teksten i #150:** «Avhengighet til 5.1» sier nå at `save.ts` allerede har `questionsUsed` og `lastAnswer`, så #146 trenger ikke legge dem inn. Dette er sjekket mot `src/app/save.ts` på `story-6-1-autosave`.
- CI på #169 kjørte da loggen ble skrevet, og var ikke ferdig. Ingen kode er endret, og jeg har ikke kjørt tester lokalt.

## 2026-12-10 kl. 10:09 — Albion812

### Oppgave
Brukeren ba meg pushe loggen og merge PR-ene til `v1.0-core` i rekkefølgen fra sjekklista. Brukeren spurte også om vi har testet på Android.

### Plan
- Merge én PR om gangen med vanlig merge-commit, uten å slette grenen. Det er repoets praksis, se #143.
- Vente på grønn CI på `main` etter hver merge, og stoppe hvis noe blir rødt eller får konflikt.
- Før #150 og #169: sjekke med `git merge-tree` at de merger rent mot `main`.

### Resultat
- **Merget i rekkefølge, med grønn CI (`check` og `e2e`) på `main` etter hver:**
  - #159 → `2a8f537`
  - #152 → `49afddd`
  - #153 → `dbfe830`
  - #150 → `d445ddb`
  - #169 → `311a998`
- **Pages-workflowen** gikk grønt (build og deploy) etter #153, #150 og #169. https://ibe160-2026.github.io/G113-rothe-storum/ svarer med HTTP 200, sjekket med curl etter #153.
- **#150:** merget rent. Loggkonflikten sjekklista nevnte var allerede løst med `53662ef`.
- **Android:** ikke testet. `accessibility-report.md` slår fast at «iOS Safari and Android were not tested», og sjekklista sier bare «a real phone». Brukeren tar mobiltesten senere i dag fra Pages-URL-en, før taggen. Android er nyttig å ta med fordi #152 gjelder Android-tilbakeknappen.
- Taggen `v1.0-core` er ikke satt.

### Åpne punkter
Ingen nye issues. Det som gjenstår før taggen, står i «Before the tag» i `release-v1.0-core.md`:
- en kort spillrunde på en ekte mobil, gjerne Android
- go fra Thomas
- taggen
- `sprint-status.yaml` (#104)

## 2026-12-10 kl. 10:16 — Albion812

### Oppgave
Brukeren ba om en simulert mobilsjekk i Chrome av Pages-URL-en (`v1.0-core`, `main` `311a998`), som forhåndstest før testen på en ekte telefon.

### Plan
- Bruke Claude in Chrome. Første forsøk feilet fordi utvidelsen ikke var koblet til. Brukeren koblet den til, og andre forsøk virket.
- Vinduet lot seg ikke krympe til mobilbredde, fordi det var maksimert. Spillet ble derfor vist i en iframe på 412×780 px på samme side, med samme opprinnelse og lagring.

### Resultat
Simulert med desktop-Chrome i mobilbredde. Dette er **ikke** en test på en ekte telefon og erstatter den ikke. Det var ingen berøring, ingen Android-tilbakeknapp og ingen mobilnettleser.

| # | Steg | Resultat |
|---|---|---|
| 1 | Åpne Pages-URL-en ved 412 px | OK, `scrollWidth` 412, ingen horisontal scrolling |
| 2 | Ny reise med navn | OK, intro og så kart: dag 1 av 30, €1,500 |
| 3 | Tog Bergen → København | OK, dag 2, €1,390. Stempelet kommer med bydagen, ikke ved ankomst |
| 4 | Bydag med Tivoli | OK, stemplet, €1,280, dag 3, Tivoli i albumet |
| 5 | Last iframen på nytt | OK, lagringen `{schemaVersion: 1}` med riktig tilstand. «Welcome back» viser navn, by, dag, penger og 1/5 |
| 6 | «Continue journey» | OK, tilbake på kartet i København med samme tilstand |
| 7 | Nettleserens tilbake med ruteark åpent | OK, arket lukkes og spillet står på kartet |
| 8 | Nettleserens tilbake på kartet | OK, reisen blir værende på kartet |

Ingen feil i konsollen. Testlagringen (`worldbound.*`) ble slettet fra Chrome etterpå, og fanen ble lukket.

### Åpne punkter
Ingen nye issues. Testen på en ekte telefon, gjerne Android, gjenstår før taggen, se «Before the tag» i `release-v1.0-core.md`.

## 2026-12-10 kl. 10:25 — Albion812

### Oppgave
Christian testet på en ekte telefon fra Pages-URL-en (`311a998`) med de 8 stegene fra den simulerte testen. Brukeren ba om å få resultatet ført inn i sjekklista og loggen, og om en kommentar på #122.

### Plan
- Christian gjorde testen på telefonen. Claude ga stegene og vurderte skjermbildet fra steg 7.
- Krysse av telefontesten i `release-v1.0-core.md`, committet rett på `main`.
- Kommentere på #122 at overlappingen også skjer i København.

### Resultat
- **Telefon:** iPhone med Vivaldi. På iOS bruker Vivaldi WebKit, samme motor som Safari.
- **Alle 8 stegene er OK.** Christian lurte på skjermbildet etter «Continue journey» (steg 7), men tilstanden var riktig: København, dag 3, €1,280, 1 av 5 stempler.
- **Det rare på kartet** følger designet: når spilleren står i København, har fjerne byer ingen ruter og vises derfor uten navn (`WorldMap.tsx`). Kartteksten «Copenhagen / stamped» ligger oppå nabomarkører. Det er samme feil som #122 (Paris), og den varige løsningen er #160 (Europa-utsnitt). Den kommer ikke fra autosave og blokkerer ikke taggen.
- **`release-v1.0-core.md`:** telefontesten er krysset av. Under «Known limitations» står det nå at Android ikke er testet, og at WebKit på en ekte iPhone bare er dekket av denne korte testen.
- **#122:** kommentert at overlappingen skjer på en ekte iPhone, med beskrivelse.
- Android er ikke testet.

### Åpne punkter
Ingen nye issues. #122 og #160 finnes fra før. Før taggen gjenstår:
- go fra Thomas
- taggen
- `sprint-status.yaml` (#104)

## 2026-12-10 kl. 10:42 — Albion812

### Oppgave
Christian spurte når kartet kan oppdateres, og hvordan det står med å la alle 8 byene ha severdigheter og arbeid, «mest mulig likt». Christian har tid i dag og i morgen, vil kutte lydeffektene og postkortet, og vil ha alt låst søndag kl. 17:00. Han ba om et utkast til en beslutningskommentar til Thomas, og om å få det lagt ut på #140.

### Plan
- Kartlegge status: severdigheter per by, innholdet til 5.2 på `story-5-2-copenhagen-paris` (#161), og #155, #157, #158 og #168 opp mot de åpne punktene i `909-…-copenhagen-questions-5-2.md` (på 5.2-branchen).
- Foreslå en plan og en kuttrekkefølge. Christian valgte å følge planen.
- Vise utkastet før det ble lagt ut. Christian godkjente det.

### Resultat
- **Severdigheter:** alle 8 byene har 2 hver, med tegning. Det er ingenting å gjøre her.
- **Arbeid, batch 1:**
  - Spørsmålene er godkjent for alle fire byene.
  - Schema-endringen for D1 er ikke laget, selv om #155 er lukket fordi Thomas godkjente den.
  - Det finnes ingen quiztegninger (#157).
  - #161 er et utkast og ligger 48 commits bak `main`.
  - #168 (skiftskjermen til 5.3, #158) er godkjent og stablet på #146.
- **Arbeid, batch 2** (Roma, Istanbul, New York, Sydney): ikke påbegynt.
- **Forslag fra Claude, som Christian tok:** sight-spørsmålene gjenbruker polaroidene i `public/assets/sights/`. Da trengs 3 nye tegninger per by, altså 12 for batch 1 eller 24 for alle 8 byene, i stedet for 20 eller 40. Dette er en endring av D3.
- **Kommentar på #140** (https://github.com/IBE160-2026/G113-rothe-storum/pull/140#issuecomment-7581796576), med tre ja/nei-punkter til Thomas:
  1. go for `v1.0-core` på `6f904c9`
  2. bytte i bufferen: lydeffektene og postkortet ut, Work batch 2 og kartet (#160 og #122) inn
  3. endringen av D3

  Kommentaren har også planen til Christian:
  - i dag: spørsmålene til batch 2
  - i kveld og fredag: tegninger og #161
  - fredag: kartet
  - lørdag: siste merge
  - søndag til kl. 17: rettinger og refleksjonsrapport

  Kuttrekkefølgen er det fulle kartet, så tegningene til batch 2, så hele batch 2.

### Åpne punkter
Ingen nye issues før Thomas har svart. Hvis han sier ja:
- PRD §9.2 og planen for siste uke må oppdateres (bufferen, og batch 2 ut av «Won't this time»)
- #157 må oppdateres med tallet på tegninger
- D3 i spec 5.2 må oppdateres

## 2026-12-10 kl. 12:04 — Albion812

### Oppgave
Christian meldte at Thomas hadde gitt go, og ba meg sette taggen `v1.0-core`.

### Plan
- Lese svaret fra Thomas på #140 før tagging.
- Sette en annotert tagg på commiten han godkjente, og pushe den.

### Resultat
- **Svar fra Thomas på #140 (11:03):**
  1. Go for `v1.0-core`: ja, på `6f904c9` eller `dd7d69f`, som har lik kode.
  2. Bufferen: først nei (11:03), så rettet (11:08). **Endelig beslutning 11:10: ja til begge, som valgfri buffer.**
     - Work batch 2 og kartet (#160) går inn. Lydeffektene og postkortet går ut.
     - Prioritet: kartet, så tegningene til batch 2, så resten av batch 2. Kuttrekkefølgen er omvendt, så kartet kuttes sist.
     - Kuttregelen fra #147 gjelder uendret: ingenting fra bufferen merges før batch 1 (#146, #168, #161), og det som ikke er merget lørdag kveld, kommer ikke med.
  3. D3, gjenbruk av severdighetstegningene: ja. Batch 1 trenger 12 nye tegninger, og #157 skal oppdateres.
- **Taggen** `v1.0-core` er satt på `6f904c9` med meldingen «v1.0-core: core + autosave» og pushet til origin.
- Etter det første svaret varslet Claude Christian om å stoppe en eventuell Roma-økt. Christian snakket med Thomas, og Thomas oppdaterte svaret (11:10). Planen står derfor, men med Thomas' prioritet: kartet foran batch 2. Christian hadde da 3 av 4 byer med spørsmål til batch 2 ferdig i det andre vinduet.

### Åpne punkter
Ingen nye issues. Det som gjenstår, er:
- ~~`sprint-status.yaml` (#104) og avkryssing av taggen i `release-v1.0-core.md`~~ Gjort: `333dda5` (taggen) og `docs: sprint status, 6-1 done (#150 merged)` (`epic-6: in-progress`, `6-1: done`).
- ~~PRD §9.2 og planen for siste uke~~ Gjort i `333dda5`:
  - PRD §9.2: buffer (a) kartet, (b) tegningene til batch 2, (c) resten av batch 2; lydeffektene og postkortet til «Won't this time»; ny endringslogg-linje for 2026-12-10.
  - Planen for siste uke: en oppdateringsnote nederst. Tabellen er urørt, fordi planen er en godkjent beslutningsprotokoll.
- #157 må oppdateres til 12 tegninger for batch 1
- D3 i spec 5.2 må oppdateres
- batch 1: #146 → #168 → #161

## 2026-12-10 kl. 12:26 — Albion812

### Oppgave
Oppdatere #157 og D3 i spec 5.2 etter at Thomas godkjente gjenbruk av severdighetstegningene (#140, punkt 3).

### Plan
- To mulige løsninger for D1:
  - **A:** 5 bilder per by, der 2 peker på polaroidene med kopiert kreditering.
  - **B:** 3 bilder per by, og sight-spørsmålene henter bildet fra `sights.json`.
- Claude foreslo først A, fordi vi hadde skrevet til Thomas at «skjemaet fra D1 endres ikke». Christian spurte om dette var anbefalingen. Claude svarte at B er bedre teknisk: én kilde for krediteringen og et enklere schema, uten merkostnad siden D1 ikke er implementert. Christian valgte B, med en melding til Thomas.
- Spec-endringen ble gjort i et midlertidig worktree på `story-5-2-copenhagen-paris`.

### Resultat
- **Spec 5.2** (`45b25c2`, pushet til `story-5-2-copenhagen-paris`, #161):
  - D3 er skrevet om til 3 nye tegninger per by (12 i alt), og sight-spørsmålene gjenbruker polaroidene. Den opprinnelige beslutningen og revisjonen er begge dokumentert.
  - D1 har nå 3 oppføringer, og `picture` er forbudt på sight-spørsmål.
  - Approach, Never (batch 2 er en egen buffer), oppgavene, akseptansekriteriet og AI involvement er oppdatert.
- **#157:** tittelen er nå «12 quiz drawings (3 per city)», og teksten er oppdatert.
- **#161:** FYI-kommentar til Thomas om 3 i stedet for 5 oppføringer, med A som alternativ hvis han vil det.
- Worktreet er fjernet.

### Åpne punkter
Ingen nye. Thomas kan be om A på #161.

## 2026-12-10 kl. 20:07 — Albion812

### Oppgave
Følge med på CI etter #146 og #168. Christian meldte at Thomas ikke fikk merget #168, så oppgaven ble å finne årsaken og gjøre PR-en klar til merge. Starte og stoppe `caffeinate` mens overvåkingen kjørte.

### Plan
- Undersøke #168: målgren, `mergeable` og sjekker.
- Gjøre en prøvesammenslåing av `origin/main` inn i `story-5-3-work-ui` i et worktree i scratchpad (ikke i hovedmappa).
- Løse konfliktene ved å beholde begge sider og kjøre samme steg som CI lokalt.
- Etter Christians ja: committe, pushe, sette #168 til å peke mot `main` og vente på CI.

### Resultat
- **Årsak:** #168 pekte fortsatt mot `story-5-1-work-rules`, ikke `main`, og var i konflikt (DIRTY) med 6.1 (autolagring) og #100 (journey-vakten).
- **Konflikter:** Fire filer, løst ved å beholde begge sider:
  - `src/ui/App.tsx`: importene; skiftets tilbake-oppføring (5.3) og journey-vakten (#100) ligger side om side; `beginJourney` nullstiller både skiftet og varselet om ulesbar lagring.
  - `src/ui/copy.ts`: kommentarlinjene for 5.3 og 6.1.
  - `.docs/implementation-artifacts/deferred-work.md`: begge de nye punktene.
  - `.docs/test-report/fr-test-map.md`: 5.3-radene i tabellen for utvidelser, og FR-20-seksjonen etter den.
- **Lokale tester:** `npm run lint` OK, `npm run build` OK, `npm test` 868 av 868, `npm run test:e2e` 63 av 63 (Chromium og desktop).
- **Commit og push:** `04bddfe` «Merge origin/main into story-5-3-work-ui» er pushet. #168 peker nå mot `main`.
- **CI på `04bddfe`:** `check` og `e2e` er grønne. #168 står som CLEAN og APPROVED (godkjenningen ble stående etter pushen).
- **#168 er ikke merget ennå.** Ved 20:07 var den fortsatt åpen. To vakter (2 t og 4 t) gikk ut på tid uten merge.
- **`main`** er uendret på `23ac198`, med grønn CI og Pages.
- `caffeinate` er stoppet, og worktreet i scratchpad er fjernet.

### Åpne punkter
- Thomas merger #168 (merge commit). Etterpå sjekkes CI og Pages på `main`, og så #161.
- Thomas bør se kort på sammenslåingen i `App.tsx` før merge.
- #161 viste UNSTABLE ved 20:03 og trenger fortsatt D1 (3 bilder), de 12 tegningene og tester.
- Observasjon, ikke verifisert: «Continue journey» (`continueJourney` i `App.tsx`) ser ikke ut til å slå på journey-vakten (#100), siden bare `beginJourney` gjør det. Etter en gjenopptatt reise kan tilbake-knappen på kartet derfor muligens forlate siden. Det er ikke opprettet noe issue; det venter på Christians godkjenning.
- Den lokale grenen `story-5-3-work-ui` i `.claude/worktrees/` står på `1263f49` og må hente ned endringene før videre arbeid der.
