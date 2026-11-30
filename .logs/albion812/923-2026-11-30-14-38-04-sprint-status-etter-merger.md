# Sprint-status etter merger

## 2026-11-30 kl. 14:38 — Albion812

### Oppgave
Christian kjørte `/bmad-help` for å se hvor prosjektet står, og ba deretter om Sprint Status. `sprint-status.yaml` på `main` var ikke oppdatert siden 28.11., selv om flere PR-er var merget (regel #104).

### Plan
- `bmad-sprint-planning` (validate + status): formatet var gyldig, men statusene lå etter.
- Statusene ble sammenlignet med de merget PR-ene og med statusen PR-beskrivelsene oppga ved merge.
- Christian kunne ikke sjekke med Thomas, og godtok anbefalingen om å sette 4.2 og 4.4 ut fra Thomas sine egne PR-tekster: `in-progress`, ikke `done`.

### Resultat
- Commit `8fc67ba` på `main`, pushet:
  - 2-4 → done (#91)
  - 3-3 → done (#101)
  - 4-2 → in-progress (#95; UJ-2 venter på 3.2/#114)
  - 4-4 → in-progress (#109; bare plan og maler, ingen playtest kjørt)
  - `last_updated` oppdatert
  - validatoren er grønn etter endringen
- Uendret med vilje:
  - 2-3 og 4-3: fortsatt in-progress
  - 2-5, 3-2 og 4-5: fortsatt backlog. De har åpne PR-er (#124, #114 og #102) og oppdateres etter merge (#104).

### Åpne punkter
- Thomas bør bekrefte 4.2 og 4.4, som er satt ut fra hans egne PR-beskrivelser.
- Playtesten (4.4) må kjøres med ekte testere før innlevering.
