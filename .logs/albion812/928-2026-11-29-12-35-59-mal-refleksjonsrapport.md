# Mal for refleksjonsrapporten (del 2)

## 2026-11-29 kl. 12:35 — Albion812

### Oppgave
Christian spurte om Claude kjente til refleksjonsrapporten, som teller 30 % av karakteren. Han la deretter malen for rapporten inn i `.docs/reference/`, slik at senere økter kan forholde seg til de faktiske kravene i stedet for å gjette.

### Plan
- Søk i repoet etter det som finnes om del 2. Treffene var sensorveiledningen for del 1 («refleksjonen over prosessen vurderes i del 2», 30 %), `.memlog.md` i briefen («process, AI critique, ethics», ingen rubrikk), forskningsspørsmål, etikk og læringsutbytte i `briefs/…/addendum.md`, og refleksjonsspørsmål i `tilbakemelding-prd.md` § 7.
- Les malen fra `~/Downloads` før den kopieres. Den inneholder bare plassholdere og ingen personopplysninger.
- Kopier den til `.docs/reference/` og commit den rett på `main`, slik veiledningen for del 1 ble lagt inn (`247bcd0`).

### Resultat
- **`.docs/reference/reflection-report-template.md`** er lagt til (`cf33d92`). Prettier-sjekken er grønn.
- **Malen avklarer:**
  - rapporten skrives av gruppen, med en individuell del (7.4);
  - lengden er 3000–5000 ord;
  - prompts og alle steg skal være med («Husk å lagre promptene deres!»), og sesjonsloggene i `.logs/` er grunnlaget for det;
  - kapitlene 5.4 Arbeidsmarkedet og 5.5 Datasikkerhet og personvern er nye og dekkes ikke av addendumet i briefen.
- **En kopi i roten av repoet** (`reflection-report-template.md`, laget kl. 12:23 av Christian) ble funnet før commit. Den var identisk med malen og usporet, og ble slettet etter at Christian sa ja. Ellers ville den vært en løs fil i rotmappen (kriterium 7).

### Åpne punkter
- Ingen nye issues. Rapporten skrives senere, og Christian har ikke bedt om et issue for den.

## 2026-11-29 kl. 12:51 — Albion812

### Oppgave
Christian ba om et utkast til refleksjonsrapporten etter malen. Han valgte selv at det skulle bli en egen PR i repoet, og at delene om refleksjon (kapittel 4–7) bare skulle ha stikkord, eksempler og spørsmål.

### Plan
- Claude sa fra om tre ting før arbeidet startet:
  - ingen historikk skal diktes opp, og alle fakta skal ha en kilde i repoet;
  - refleksjonene og 7.4 skrives ikke av KI;
  - gruppen må sjekke om emnet tillater KI-hjelp til utkastet, og i så fall skrive det åpent i 5.2.
- Kildene var:
  - sesjonsloggene, søkt etter avviste og rettede KI-forslag, rotårsaker og menneskelige beslutninger;
  - git-historikken, med tilbakemeldingene fra faglærer i oktober og november;
  - issues (#5, #11, #26, #97, #104, #125) og PR-reviewene (#95, #109);
  - briefen med addendumet (etikk, forskningsspørsmål), og `package.json`.
- Utkastet ble skrevet i en worktree (`.claude/worktrees/reflection-report`) på branchen `reflection-report-draft`, laget fra `origin/main` (`5b8c129`).

### Resultat
- **`.docs/refleksjonsrapport-utkast.md`** (omtrent 2600 ord, 25 `TODO`-merker) er committet som `a4b65ea` og pushet. Prettier-sjekken er grønn.
  - **Kapittel 1–3** er skrevet ut med kilder: tre tekniske utfordringer (#26 flyttall, `popstate`/#91, #97 og `applyFrozen`), utfordringene i samarbeidet, og de KI-spesifikke utfordringene med tall for avviste review-funn og faktasjekken.
  - **Kapittel 4–7** har bare stikkord og spørsmål. 7.4 står tom, og 5.4 har ingen kilde i repoet.
- **Draft-PR [#126](https://github.com/IBE160-2026/G113-rothe-storum/pull/126)** («Utkast til refleksjonsrapport (del 2)») er åpnet mot `main`, med Thomas som reviewer og Christian som assignee. Den har etiketten `documentation`.
  - En relativ lenke til malen i PR-beskrivelsen pekte feil og ble byttet til en absolutt lenke.

### Åpne punkter
- Ingen nye issues. Det som må avklares står som en sjekkliste i #126: om emnet tillater KI-hjelp til utkastet, student-ID og dato, oppdaterte tall, og format for innlevering.
