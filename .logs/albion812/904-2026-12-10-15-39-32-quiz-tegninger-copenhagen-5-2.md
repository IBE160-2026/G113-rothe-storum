# Quiztegninger København (Story 5.2, D3, #157)

## 2026-12-10 kl. 15:39 — Albion812

### Oppgave
Christian ville ta de 12 tegningene til batch 1 (#157) før batch 2, i tråd med kuttregelen på #140. Han begynte med København: tre nye quizbilder (mat, dyr og ett motiv til) i samme stil som sight-polaroidene. Til slutt ba han om at instruksen til subagentene ble tatt vare på, så de neste byene går fortere.

### Plan
- Valgte motiver og koblet dem til spørsmålene. Christian valgte **løsning B**: bildet vises sammen med spørsmålet, før spilleren svarer, og vi godtar at det kan røpe litt av svaret. Dermed trengs ingen endring av quizskjermen i 5.3.
- Fant referansefotoer på Wikimedia Commons og sjekket hver kandidat visuelt. Christian så dem på en lokal side, og de anbefalte bildene ble godkjent.
- Laget egne førsteutkast (v1). Christian avviste dem: «Første utkast er langt ifra bra nok». Han ba om design-subagenter, instruert slik som for polaroidene og gatetegningene ([924-…-gatetegninger-etter-referansefoto.md](924-2026-11-29-20-48-19-gatetegninger-etter-referansefoto.md)).
- Brukte én `general-purpose`-subagent per tegning, alle parallelt. De jobbet med rutenett og overlegg på fotoet, render i headless Chrome, utsnitt på zoom, sjekk i appstørrelse og i mørk modus. Hovedøkten kontrollerte hver runde og sendte tegninger tilbake før Christian så dem. Christian vurderte hver runde på et kontaktark i scratchpad.

### Resultat
- **Runde 1:** Claudes egne utkast (v1), avvist av Christian.
- **Runde 2:** subagentene. Hovedøkten sendte hjorten tilbake én gang, fordi skraveringen gjorde dyrene stripete og flate.
- **Runde 3:** Christian ba om nytt foto med ett wienerbrød, bedre hjorter (eller et nytt foto) og et frittstående tårn. Nye fotoer valgt av Claude: *Spandauer med creme.JPG* (Nillerdk, CC BY 3.0) og *Fallow Deer Buck – Margam Deer Park* (Mick Lobb, CC BY-SA 2.0). Hovedøkten sendte tilbake:
  - hjorten, for å få bort kjønnsdusken og få mer tusj og bedre tre;
  - spandaueren, som ble lest som kake og «ansikt». Det idealiserte forsøk 2 ble stivt.
- **Runde 4:** Christian godkjente Rundetårn, valgte forsøk 1 av wienerbrødet («brush den, zoom pittelitt ut, rett opp i tallerkenen») og ba om en slankere hjort, litt mer utzoomet og med tettere gress. Han godkjente alle tre sammen med polaroidene: «det er greit. bra jobbet».
- **Commit `1e22cf6`:** `tools/sight-drawings/quiz-copenhagen-{wienerbrod,deer,round-tower}.py` og `public/assets/quiz/copenhagen-*.svg` (40, 56 og 54 KB). Alle tre er CC BY-SA 4.0, og kreditlinjen står i første kommentarlinje i hvert skript.
- **Commit `c6168f1`:** `tools/sight-drawings/QUIZ-PICTURES.md` med fremgangsmåten, en mal for instruksen til subagentene og lærdommene fra København.
- **Verifisert av hovedøkten:** `npx vitest run tests/content` 120/120. Alle tre SVG-ene er sjekket mot innholdsreglene: viewBox, temaet først, ingen tekst, skript, bilder eller lenker, og fyll bare i maskene. Hele unit-test-suiten er ikke kjørt, fordi D1-skjemaet ikke finnes ennå.
- Ingenting er pushet. Ingen issues er opprettet eller endret.

### Åpne punkter
- Paris, Tokyo og London (9 tegninger) etter `QUIZ-PICTURES.md`. Hører til #157.
- D1: `pictures` i spørsmålsfilene for København, med kreditering (kilde, forfatter, lisens) og alt-tekst. README-kreditering. Hører til #157 og #161.
- Spec 5.2 bør få to oppføringer: løsning B (bildet vises før svaret, Christian 2026-12-10), og at hjortefotoet er fra Margam, ikke Dyrehaven. Hører til #157.

## 2026-12-10 kl. 15:50 — Albion812

### Oppgave
Pushe København-tegningene og sette opp parallelt arbeid: én terminal per by for Paris, Tokyo og London.

### Plan
- Sjekket at bare de tre commitene fra økten var upushet. Pushet etter Christians «Push».
- Christian valgte tre terminaler fremfor én terminal med 9 subagenter (Claude anbefalte tre terminaler hvis han ville styre én by av gangen, og nevnte at han blir flaskehalsen for godkjenninger).

### Resultat
- Pushet `45b25c2..3819865` til `story-5-2-copenhagen-paris` (PR #161 viser nå tegningene).
- Opprettet branchene `story-5-2-quiz-{paris,tokyo,london}` fra `3819865`, i worktreene `.claude/worktrees/quiz-{paris,tokyo,london}`. Upstream er fjernet, så en `git push` ikke kan treffe batch 1-branchen ved et uhell.
- Regler for terminalene: hver endrer bare sine egne quiz-filer (ikke `lib.py`, spec, README, `QUIZ-PICTURES.md` eller spørsmålsfiler). Loggnumrene er faste: Paris 903, Tokyo 902, London 901. Hver by merges inn i `story-5-2-copenhagen-paris` etter at Christian har godkjent den. Lærdommer samles i `QUIZ-PICTURES.md` etterpå.

### Åpne punkter
- Paris, Tokyo og London tegnes i hver sin terminal (#157).
- Etterpå: merge av de tre branchene inn i `story-5-2-copenhagen-paris`, og oppdatering av `QUIZ-PICTURES.md` med nye lærdommer.

## 2026-12-10 kl. 20:31 — Albion812

### Oppgave
Samle batch 1 på `story-5-2-copenhagen-paris` (#161): merge Paris, Tokyo og London, legg lærdommene fra #177 inn i `QUIZ-PICTURES.md` og kjør testene. Ikke merge noe til main: spec 5.2 D2 (#158) krever at 5.3-skiftskjermen (#168) merges først eller samtidig. Ingen push uten ja.

### Plan
- Merget hver by etter at Christian hadde godkjent tegningene (loggene 903, 902 og 901). Merget i worktreen `.claude/worktrees/story-5-2-copenhagen`, ikke i hovedmappen.
- Sjekket at alle tre by-worktreene var rene og ferdig merget før terminalene ble lukket.
- Forslaget i kommentaren på #177 (Londons og Tokyos lærdommer) ble lagt inn direkte på batch-branchen i stedet for i `quiz-london`, slik at det ikke trengtes en ekstra merge. Christian så diffen og sa ja før commit.

### Resultat
- Merger inn i `story-5-2-copenhagen-paris`:
  - Paris `f391956`;
  - Tokyo `983ad68`;
  - London `7340b7d`;
  - Londons siste loggcommit `de88d6f`, merget etterpå.
- Ingen av mergene ga konflikter. Alle 12 quiz-SVG-ene ligger i `public/assets/quiz/`.
- `830dbf3`: `QUIZ-PICTURES.md` har fått forslaget fra #177:
  - tillegg i steg 2, 3 og 5 (bakgrunnslandemerker, ENOTFOUND-fortsettelse, kontaktarket åpnes med `open`);
  - unntaket for mørke motiver (80 KB) i briefen;
  - en ny seksjon, «Lessons from Tokyo and London».
  - Merge-statusdelen fra kommentaren er ikke tatt med i dokumentet.
  - Commiten har `Closes #177`, så issuen lukkes når den kommer inn i main.
- Tester på batch-branchen:
  - `npx vitest run tests/content`: 120/120;
  - `npx vitest run`: 53 filer, 684/684;
  - `npm run lint`: ok;
  - `npm run build`: ok.
  - Playwright (e2e) er ikke kjørt.
- Pushet `b680c02..c726511` etter Christians ja.
- Worktreene `quiz-paris`, `quiz-tokyo` og `quiz-london` er slettet etter at Christian ba om det. Før slettingen var de rene og ferdig merget. Branchene finnes fortsatt.
- `7d25de8`: spec 5.2 er oppdatert (#178). Tegneoppgaven er krysset av, og det er lagt inn en ny Implementation Notes-post med beslutning B, hjortefotoet fra Margam, 80 KB-unntaket for ravnene og The Shard tegnet ferdig. Den låste Intent-delen er urørt. Commiten har `Closes #178`.
- Lisensen for Paris-tegningene er avklart etter den eksisterende regelen i `tools/sight-drawings/README.md`: CC BY-SA 4.0 etter CC BY- eller CC BY-SA-foto, CC0 1.0 etter PD- eller CC0-foto. Alle tre Paris-tegningene blir CC BY-SA 4.0. Av de 12 tegningene er det bare `tokyo-onigiri` og `london-tube` som blir CC0 1.0. Regelen er lagt inn i steg 6 i `QUIZ-PICTURES.md` (`05d111a`). Tabellen for alle 12 er postet på #176 (issuecomment-7601036332).

### Åpne punkter
- Batch 1 venter på at Thomas går gjennom #161. #179 skal gjøres før eller sammen med merge.

## 2026-12-10 kl. 22:41 — Albion812

### Oppgave
Ta #155: legge bildefeltet (D1) inn i spørsmålsskjemaet og -filene, og deretter README-krediteringen (#176). Christian godkjente planen, alt-tekstene og en issue for visningen.

### Plan
- Merget `origin/main` inn i batch-branchen, fordi 5.1-skjemaet fra #146 bare fantes i main. Det ga ingen konflikter. Etterpå feilet bare de to testene som forventet tom spørsmålsmappe. `npm ci` måtte kjøres fordi main hadde fått `@axe-core/playwright`.
- Thomas godkjente D1 på #155. Han ba om skjematester for antall bilder, kjent `picture`, påkrevd `licence` og `source`.
- Claude anbefalte to commits: D1 med `Refs #176` og README med `Closes #176`. Christian valgte det.

### Resultat
- `7e8c179` D1:
  - Typer: `QuizPicture`, `QuestionSequence.pictures` og `Question.picture`, pluss `QuestionView.picture`.
  - Skjemaet avviser feil antall, ukjent eller ubrukt bilde, `picture` på et sight-spørsmål, feil sti, en id brukt to ganger, manglende lisens, `source` som ikke er en URL, og alt-tekst over 120 tegn.
  - `nextQuestion` gir quiz-tegningen, severdighetens polaroid for et sight-spørsmål, eller `null`.
  - De fire spørsmålsfilene har fått 3 bilder hver, koblet slik:
    - København: q05, q06 og q10;
    - Paris: q04, q07 og q08;
    - Tokyo: q01, q04 og q07;
    - London: q01, q07 og q09.
  - Nye tester sjekker de ekte filene: at svaret på hvert sight-spørsmål står i faktaen, at hvert bilde har én SVG som følger NFR-7, og at kreditering og lisens stemmer med skriptet.
- Fire alt-tekster røpet svaret (hjort, hane, risboller og mårhund). De ble skrevet om før Christian så dem.
- `d759bc5` README:
  - et avsnitt om spørsmålsfilene under «Editing game content»;
  - quiz-tegningene og en krediteringstabell for alle 12 under «Content and image credits».
  - Commiten har `Closes #176`.
- Tester:
  - `npx vitest run`: 58 filer, 829/829;
  - `npm run lint`, `tsc -b` og `npm run build`: ok.
  - Playwright (e2e) er ikke kjørt.
- #179 er opprettet: skiftskjermen i 5.3 skal vise quiz-bildet. Dette ble godkjent av Christian.
- Kommentar til Thomas på PR #161 (issuecomment-7601470439). Den oppsummerer D1, tegningene, spec, README og testene, og ber om gjennomgang. Rekkefølgen er #168 før eller samtidig med denne PR-en (D2).
- PR #168 (5.3) er merget til main (`2e59c39`) etter Christians ja. Den var godkjent av Thomas, og CI (check og e2e) var grønn. Branchen er ikke slettet. PR #161 er markert klar for gjennomgang. Batch-branchen kan merges med main uten konflikter (`git merge-tree`).

### Åpne punkter
- #179 tas fredag 11.12 (Christian). Først merges main med #168 inn i batch-branchen. Deretter vises `question.picture` på quizkortet i `ShiftScreen.tsx`, med en test for quiz-tegning, polaroid og ikke noe bilde.
- Batch 1 venter på at Thomas går gjennom #161, og skal merges innen lørdag 12.12 kveld (stopp 4).

## 2026-12-11 kl. 09:13 — Albion812

### Oppgave
Fortsette fra planen i forrige seksjon: merge `main` inn i batch-branchen, ta #179 (vise bildet på quizkortet), teste og pushe. Christian ga to skjermbilder av planen fra i går kveld, og sa ja til den reviderte planen og til commit og push.

### Plan
- Ved oppstart fant Claude at Thomas hadde bedt om endringer på #161 (2026-12-10 kl. 23:05). Etter merge med `main` ga branchen 2 tsc-feil og 17 tester som feilet. Planen ble utvidet: først Thomas' rettinger, så #179. Christian godkjente det.
- Claude anbefalte å følge Thomas' løsning (`pictures` i fiksturene) og ikke gjøre feltet valgfritt i typen, fordi skjemaet krever det. Christian godtok det.
- To commits: rettingene med `Refs #161`, og #179 med `Closes #179`.

### Resultat
- `b695a50`: merget `origin/main` (#146 og #168) inn uten konflikter. Feilene Thomas fant, ble gjenskapt.
- `d2e2f92` (`Refs #161`):
  - `pictures` er lagt inn i fiksturene `tests/ui/CityDayCard.test.tsx` og `tests/ui/workFlow.tsx`;
  - `CityDayApp.test.tsx` forventer nå arbeidskortet etter første bydag («Work a shift», «Plan another day · €X»).
  - Tre e2e-tester feilet av samme grunn, og Thomas kunne ikke se det fordi bygget stoppet på tsc. Disse er rettet: `accessibility.spec.ts`, `city-day.spec.ts` og `pre-playtest.spec.ts`.
- `f11940e` (`Closes #179`):
  - `ShiftScreen.tsx` viser `question.picture` som `<img>` med `imageAlt`, under spørsmålet og før svaret (løsning B).
  - Bug funnet med Playwright-skjermbilde på 375×812: bildet skjøv tilbakemeldingen under den festede knappen, så fokus landet på tekst som var dekket. Rettet med `scroll-margin-bottom` i `ShiftScreen.module.css`.
  - Ny enhetstest i `ShiftScreen.test.tsx` for de tre tilfellene: quiz-tegning, polaroid og ikke noe bilde.
  - Ny e2e-test `tests/e2e/shift-picture.spec.ts` på den ekte København-fila: Tivoli-polaroiden på q02, hjorten på q05 med alt-tekst og et bilde som laster, og tilbakemeldingen over knappen.
  - Claudes første versjon av e2e-testen antok feil at q01–q04 ikke har bilde, men q02 er et sight-spørsmål. Testen ble rettet, ikke koden.
  - Mutasjonssjekk: begge testene feiler når endringen fjernes.
- Skjermbilder i lys og mørk modus på 375 px viser at tegningen følger fargemodusen.
- Tester på `f11940e`:
  - lint og `tsc -b`: ok;
  - `npx vitest run`: 63 filer, 886/886;
  - `npm run build`: ok;
  - Playwright: 64/64.
- Pushet `a4b198a..f11940e` etter Christians ja. Kommentar til Thomas på #161 (issuecomment-7614299575). CI var i gang da loggen ble skrevet.
- #179 lukkes automatisk når #161 merges til `main`.

### Åpne punkter
- Thomas må gjennomgå `d2e2f92` og `f11940e` på #161 på nytt og godkjenne. Batch 1 skal merges innen lørdag 12.12 kveld (stopp 4). Dette følges opp på PR #161, ikke som ny issue.
- Forslag, ikke opprettet: en issue for at UJ-3-testen bruker TEST-sekvensen for Tokyo i stedet for den ekte fila (Thomas' merknad, blokkerer ikke). Venter på Christians godkjenning.
