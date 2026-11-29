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
