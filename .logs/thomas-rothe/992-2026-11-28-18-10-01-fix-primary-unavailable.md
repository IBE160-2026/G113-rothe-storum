# Utilgjengelig primærknapp så aktiv ut

## 2026-11-28 kl. 18:10 — Thomas Rothe

### Oppgave
Del av den selvstendige 4.2-økten, fase 5: rette tilgjengelighetsfeil i Thomas sine skjermer.

### Plan
- **Funnet under 4.2 (KI):** `controls.primary` hadde ingen stil for `aria-disabled`. Et utilgjengelig «Choose how to travel» så derfor ut som en aktiv knapp, i strid med DESIGN → `button-unavailable`.
- Feilen finnes på `main`, så den rettes i en egen liten PR fra `main` (`31c519b`), uavhengig av #83, #91 og #95.

### Resultat
- **KI (Claude Code, Opus 5.5):** la til stilen `.primary[aria-disabled="true"]` etter DESIGN: `unavailable`, `on-unavailable` og stiplet `slot-dash`-kant. Bare tokens er brukt.
- **Tester:**
  - e2e `unavailable.spec.ts` sammenligner beregnede farger med tokens; den feiler uten rettelsen;
  - lint ok; e2e i Chrome grønn.

### Åpne punkter
- Blokk-ikonet fra DESIGN (`icon: block glyph`) er ikke lagt i knappen. Grunnteksten står ved siden av knappen, og stiplet kant skiller den fra en aktiv knapp. Vurderes i 4.3.
