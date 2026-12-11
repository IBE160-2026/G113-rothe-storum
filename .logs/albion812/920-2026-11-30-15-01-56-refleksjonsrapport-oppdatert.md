# Refleksjonsrapport: utkastet oppdatert

## 2026-11-30 kl. 15:01 — Albion812

### Oppgave
Christian ba om et utkast til refleksjonsrapporten. Det fantes allerede et utkast fra 29.11 i draft-PR #126 (grenen `reflection-report-draft`, med egen worktree). Det ble oppdatert i stedet for å lage et nytt.

### Plan
- Lese det eksisterende utkastet og hente ferske tall med `gh` og `git`.
- Holde samme prinsipp som før: fakta med kilde i kapittel 1–3, og bare stikkord og spørsmål i kapittel 4–7. Personlig refleksjon (7.4) står tom.

### Resultat
- **Commit `ffb26e0` på `reflection-report-draft`**, pushet etter Christians ja. #126 er fortsatt draft.
- **Lagt til:**
  - tall per 30.11 (54 merget og 6 åpne PR-er, 66/44 issues, 501 commits og 94 logger på `main`, 571 enhetstester);
  - status etter mergene 29.11;
  - Utfordring 4 (mergen som Git løste feil, logg 921);
  - gatetegningene (#106, #112) i 3.3, 4.2, 5.1 og 5.2.
- Omtrent 3 200 ord og 26 `TODO`-er.
- **Rettet av Claude før commit:** et sitat som var gitt ut for å være NFR-8-teksten, hadde ingen kilde og ble fjernet. Regelen fra EXPERIENCE står nå som fritt gjengitt.

### Åpne punkter
- Punktene i #126 er uendret: om emnet tillater KI-hjelp til utkastet, student-ID og dato, tallene på innleveringsdagen og formatet. Vurderingene i kapittel 4–7 og 7.4 skal skrives av gruppen.

## 2026-12-11 kl. 17:58 — Albion812

### Oppgave
Christian spurte hvordan det sto med refleksjonsrapporten, og ba deretter om å oppdatere tallene og stikkordene i utkastet (#126) med det som har skjedd siden 8.12.

### Plan
- Statussjekk: utkastet hadde ca. 3 700 ord og 27 `TODO`-er, og var sist endret 8.12 (`132378a`). Kapittel 2–3 var skrevet ut, kapittel 4–7 hadde bare stikkord, og 7.4 sto tom.
- Kilder: loggene 901–909 på `main`, PR-ene #146, #161, #168, #169, #170 og #181, `gh` for PR- og issue-tall, `git` for commits og logger, og CI-kjøringen på `main` (`db56de8`) for testtall.
- Forslaget ble vist i chat og godkjent av Christian før det ble skrevet inn. Samme prinsipp som før: bare tall og stikkord med kilde, ingen vurderinger.

### Resultat
- **Commit `59e8c3d`** på `reflection-report-draft` (worktree `.claude/worktrees/reflection-report`), ikke pushet. Prettier er grønn. Ca. 4 250 ord, fortsatt 27 `TODO`-er.
- **Tall per 11.12:** 81 merget og 3 åpne PR-er, 95/71 issues, 855 commits og 132 logger på `main`, 886 enhetstester, 68 e2e og 32 playtest-e2e (2.2 og 4.1).
- **Lagt til:**
  - 2.4: release `v1.0-core`, bufferbyttet og D3 10.12, Work i `main` (#146, #168, #161), og det som er åpent (#181, #171, #160);
  - 3.1: «samme mønster igjen» under utfordring 5 (#161 feilet sammen med `main`, #168 pekte mot feil base);
  - 3.3: siste uke 9.–11.12 (5.3-reviewen, quiztegningene, feil fra Claude som ble rettet, godkjenning uten egen testkjøring, faktasjekken i batch 2, driftsfeil);
  - 4.2: én linje om 5.3-reviewen.
- **Rettet før commit:** «Kartet (#160) er ikke startet i `main`» ble endret til «er ikke merget», fordi det ikke var sjekket om arbeid var startet.

### Åpne punkter
- Ingen nye issues. Punktene i #126 er uendret: KI-hjelp til utkastet, student-ID og dato, tall på innleveringsdagen og format. Kapittel 4–7 og 7.4 skrives av gruppen.

## 2026-12-11 kl. 18:10 — Albion812

### Oppgave
Christian ba om å rette utkastet etter at batch 2 (#181) ble merget mens forrige oppdatering ble pushet.

### Plan
- Sjekket merge-tidspunktet med `gh` (16:58 UTC, `9c6fc06`) og sprint-status-commiten `44072bf` (Epic 5 ferdig).
- Rettet bare linjene som ble feil, og PR-tallene.

### Resultat
- **`b080066`** på `reflection-report-draft`: 2.4 sier nå at #181 er merget 11.12 og at Epic 5 er ferdig; bare kartet (#160) står som åpent. 82 merget PR-er i 2.2 og 4.1.
- **`44dd0ea`:** antall åpne PR-er rettet fra 2 til 4. Jeg skrev først 2, men en ny sjekk viste at #182 og #183 var åpnet like før.
- Begge er pushet til #126. Prettier er grønn.

### Åpne punkter
Ingen nye. Tallene endrer seg fortsatt og oppdateres på innleveringsdagen (sjekklista i #126).
