# Beslutninger før Work-epicen (#6, #7, #8)

## 2026-11-30 kl. 17:11 — Albion812

### Oppgave
Brukeren ba meg lese logg 921 og 922 og spurte hva som var neste frie issue. Status var at PR #128 (#88) og #129 (#86, #46) venter på Thomas, at #125 venter på #112, #114 og #124, og at den andre sesjonen har #124 og #123. Ingen issue var helt fri. Brukeren valgte avklaringene for Epic 5, #6, #7 og #8, og sa «Ja til alt. #8 streng lesing».

### Plan
- Logg 921 og 922 lå ikke på `main`, men på PR-grenene (`gh-86-46-visual-check` og `gh-88-travel-preview-test`). Det finnes to filer med nummer 921: én på #129 og én på #124 (`921-…-story-2-5-merge-main-og-123.md`).
- Alle 22 åpne issuer ble sjekket mot filene i de åpne PR-ene og mot avhengighetene sine. Ingen var både fri og klar. #100, #122 og #79 overlapper #114 eller #124. #52, #120 og #121 venter på Thomas. #9 hører til Story 5.3. #6, #7 og #8 er rene dokumentavklaringer som ingen PR rører.
- Grunnlaget var PRD-en (FR-13, FR-15, FR-16, FR-23, §9.2, §11 OQ6/OQ7, §12), `epics.md` → Epic 5/7, addendum §5, `sprint-plan.md` (S4 7.–13. des.) og `src/rules/end.ts`.
- Utkastet ble vist i chatten før noe ble skrevet. Brukeren godkjente alt og valgte streng lesing for #8.
- Arbeidet ble gjort i worktreen `../Worldbound-gh-6-7-8` på branchen `gh-6-7-8-epic-5-decisions`, laget fra `origin/main` (`ba125a2`). Upstream til `main` ble fjernet.

### Resultat
- **Commit `34d7f32`**, PR **#130** (Closes #6, #7, #8). Thomas sin review er det som bekrefter beslutningene.
  - **`prd.md`:**
    - Ny §9.9 med Decision O: arbeid tilbys bare der hele sekvensen på 15 spørsmål er merget og reviewet.
    - Decision P: et skift som er tilgjengelig her og nå hindrer «stranded», og en bydag som først må låse opp et skift teller ikke.
    - FR-13 «Out of days» krever nå også at ingen skift er tilgjengelig. Hullet ble funnet under gjennomgangen.
    - FR-15 og FR-16 er justert.
    - OQ6 er løst og OQ7 er utsatt (retningen som er oppført gjelder).
    - §12-antakelsen er bekreftet, og revisjonsloggen har fått en oppføring.
  - **Ny fil `.docs/implementation-artifacts/decision-proposal-epic-5.md`:** alternativer, avviste valg, konsekvenser og testtilfeller for Story 5.1.
- Anbefalingene er Claudes. Valget av streng lesing er brukerens. Den utvidede lesingen er ført som avvist, fordi den er vanskeligere å teste.
- Det er ikke kjørt noen tester. Ingen tester eller lint leser `.docs/`, og Prettier ignorerer mappa. Ingen av de åpne PR-ene endrer PRD-en, sjekket med `gh pr diff --name-only`.

### Åpne punkter
- Thomas må reviewe #130. Ved endringer i reviewen må PRD-en og notatet oppdateres.
- Når #130 er merget, bør Epic 5-teksten i `epics.md` peke til Decision O og P, i stedet for «Decide OQ6 first» og «confirm the FR-13 assumption». Det er ikke gjort, fordi det ikke var med i den godkjente lista.
- ~~Story 5.3 (#9) trenger en ny `work.unavailable`-tekst for «no work in this city» (Decision O).~~ Kommentert i #9 samme dag, se under.
- ~~Nummer 921 finnes to ganger (på #124 og #129).~~ Løst samme dag, se under.
- Ingen nye GitHub-issues er opprettet.

## 2026-11-30 kl. 17:30 — Albion812

### Oppgave
Brukeren spurte hva som gjenstår, og valgte så punkt 1: å rette loggen med dobbelt nummer 921.

### Plan
- Loggen på #129 (`921-2026-11-30-15-03-31-visuell-sjekk-86-46.md`) skulle få nytt nummer. Den på #124 hører til den andre sesjonen og ble ikke rørt.
- Ingen filer og ingen PR-tekst viste til det gamle filnavnet.
- 918 var foreslått, men er allerede tatt av en annen sesjon (`918-…-playtest-oppsett-4-4.md`). Derfor ble det 917, som ingen branch bruker.

### Resultat
- Commit `2549c11` på `gh-86-46-visual-check`: `git mv` 921 → 917, uten endringer i innholdet. Den er pushet etter brukerens ja og ligger nå i PR #129.
- 917 kommer foran 919 og 920 selv om den er skrevet tidligere, så rekkefølgen er ikke helt kronologisk. Det er valgt fordi det viktigste er at numrene ikke kolliderer.

### Åpne punkter
- Ingen nye.

## 2026-11-30 kl. 17:40 — Albion812

### Oppgave
Pushe loggen til #130 og ta punkt 2: si fra i #9 at Story 5.3 trenger en ny UI-tekst etter Decision O.

### Plan
- Loggen (`643381c`) ble pushet til `gh-6-7-8-epic-5-decisions` etter brukerens ja.
- Kommentaren ble skrevet som utkast og vist til brukeren, som svarte «Post som den står».

### Resultat
- Kommentaren er postet på #9 (issuecomment-7285170760) og inneholder tre forslag fra Claude:
  - den nye teksten «No work in {city} yet.» [ASSUMPTION];
  - at denne grunnen går foran «Spend a city day here first to find work.»;
  - at «Start a shift» vises som utilgjengelig, eller at skift-tilbudet skjules (avgjøres i Story 5.3).
- **Avvik:** Claude la til attribusjonslinja «Skrevet av Christian Storum med assistanse fra Claude Code.», som ikke var med i det godkjente utkastet. Det følger mønsteret fra #79, og brukeren har fått beskjed.

### Åpne punkter
- Ingen nye. Fortsatt åpent fra over: review av #130, oppdatering av `epics.md` etter merge, og spørsmålet til Thomas om polaroid-høyden (logg 917, punkt 3).

## 2026-11-30 kl. 17:50 — Albion812

### Oppgave
Pushe loggen til #130 og ta punkt 3: legge spørsmålet om polaroid-høyden fra logg 917 fram for Thomas.

### Plan
- Loggen (`f457533`) ble pushet til `gh-6-7-8-epic-5-decisions` etter brukerens ja.
- Claude anbefalte en kommentar på #129 i stedet for en egen issue, fordi bevisene ligger i den PR-en og Thomas reviewer den uansett.
- Tallene ble hentet fra `measurements.json` på `gh-86-46-visual-check`:
  - Print i appen: 118 × 171 px, med foto 104 × 78.
  - Mockupen: bredde 118, foto 106 × 62. Hele printen i mockupen ble ikke målt.
- Utkastet ble vist med attribusjonslinje, og brukeren svarte «Ja».

### Resultat
- Kommentar på PR #129 (issuecomment-7285227580). Den spør om 4:3-høyden er ok, og gir to alternativer hvis Thomas vil ha J1-høyden: beskjære fotoet bare i summary, eller en smalere print. Begge ville blitt en egen issue og blokkerer ikke #129.
- Kommentaren oppgir ikke hvor mye høyere printen er i piksler, fordi den ikke er målt i mockupen.

### Åpne punkter
- Thomas svarer på polaroid-spørsmålet i #129. Det opprettes en issue bare hvis han vil ha en endring.
- Fortsatt åpent: review av #128, #129 og #130, og oppdatering av `epics.md` etter at #130 er merget.

## 2026-11-30 kl. 18:20 — Albion812

### Oppgave
Brukeren ba om tre ting: en oversikt over hva Thomas må gjøre, en vurdering av om #112 kunne merges, og en samlet liste over det som må fikses, laget som en side brukeren kan dele med Thomas.

### Plan
- Oversikten bygger på `gh pr list`, `gh issue list`, team-fordelingen i `sprint-plan.md`, `sprint-status.yaml` og de punktene i `deferred-work.md` som ikke er merket som gjort.
- **#112:** Claude frarådet merge. Thomas godkjente `cbb56cb` (28.11.), og alle 8 gatetegningene er tegnet på nytt etterpå. I tillegg var e2e rød på `af68219`. Brukeren sa ja til å kjøre jobben på nytt og be om ny review, og kommentaren ble vist før den ble postet.
- Siden ble laget fra Docs-typen (Claude Docs), med én skriveoperasjon per seksjon.

### Resultat
- **#112:**
  - Kommentar til Thomas (issuecomment-7285470353) om at tegningene er nye, at NFR-8 er godkjent (`d2ee25d`), og at avviket «kjente gater» i stedet for «no landmark clichés» trenger ja fra UX-eieren.
  - Ny review er forespurt (`gh pr edit --add-reviewer`).
  - Den feilede jobben ble kjørt på nytt (run 46429087605) og **feilet igjen**: UJ-1 på WebKit fikk tidsavbrudd på «Plan the day» i London-kortet, og 44 av 45 tester besto.
- **Funn om #112, ikke bekreftet:**
  - Appkoden er lik i `d2ee25d` (grønn) og `af68219`, og `main` har bare fått nye logger.
  - UJ-1 på WebKit tok 14,7 s på `main`, 52,5 s på `d2ee25d` og over 60 s på `af68219`. Gatetegningene er 116–391 kB per SVG.
  - Trolig årsak er at WebKit bruker lang tid på å tegne de tunge SVG-ene. Etter brukerens beskjed tar den andre økten over feilsøkingen, og Claude endret ingenting.
- **Siden «Worldbound – hva som gjenstår før innlevering»** (https://claude.ai/artifact/PDyFnnyd4cQeunTtMCMBCu) har seks seksjoner:
  - Thomas først;
  - åpne PR-er (tabell);
  - feil som må rettes;
  - manuelle sjekker og playtest;
  - kodekvalitet, med 8 utsatte punkter;
  - sprint og innlevering (tabell).
  Siden er privat til brukeren deler den.

### Åpne punkter
- Kommentaren på #112 sier «jobben kjøres på nytt». Den er utdatert nå som den nye kjøringen feilet, og den andre økten følger opp.
- #113 ser ut til å være løst av #112, men #112 lukker bare #106. Det er ikke endret uten ja.
- Det utsatte punktet om MenuSheet/RouteSheet (Esc etter klikk, EC5) er en tastaturfeil uten egen issue. Det er foreslått som issue, men ikke opprettet.
- Ingen nye GitHub-issues er opprettet.
