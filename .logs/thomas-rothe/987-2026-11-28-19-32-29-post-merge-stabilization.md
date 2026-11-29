# Stabilisering etter merge av #83 og #99

## 2026-11-28 kl. 19:32 — Thomas Rothe

### Oppgave
Christians to ikke-blokkerende oppfølginger, og å holde #91, #95 og #105 i takt med `main`.

### Plan
- **Status:**
  - `main` = `b5764f6`, med #83 og #99 merget av Christian;
  - #92 er ikke startet;
  - #101 venter på Thomas sin review;
  - Christian har opprettet #106 (gatetegninger, hans) og branchen `gh-104-sprint-status-on-main` (PR-er endrer ikke `sprint-status.yaml`).
- Egen gren `fix-a11y-followups` fra `main`.

### Resultat
- **KI (Claude Code, Opus 5.5):**
  - `expect(arrival).toBeVisible()` i `contrast.spec.ts` og `text-200.spec.ts`;
  - stiplet kant på utilgjengelig `.small` i bydagskortet;
  - ny e2e-test med en sti funnet via reglene (Tokyo med €0, bare fly). Den feiler uten kanten.
- **Tester:** lint og typesjekk ok; `npm test` 494/494; build ok; e2e 15/15 to ganger.
- I tråd med #104 er `sprint-status.yaml` ikke endret.

### Åpne punkter
- #92 (Christian). #91 venter på den.
- Reviewen av #101 og UX-beslutningene på #94 (Thomas).
- #106: når feltet `streetDrawing` finnes, må `MapScreen` sende det videre til `ArrivalSheet`. Det er én linje, hos Thomas.
