# Prosjektstatus og merge av godkjente PR-er

## 2026-11-28 kl. 19:02 — Albion812

### Oppgave
Brukeren ba om en statussjekk av prosjektet. Deretter ba de om push hvis det ikke var gjort, merge av godkjente PR-er og oppdatering av `sprint-status.yaml` så den stemmer med det som faktisk er merget.

### Plan
- Sjekke git-status mot `origin/main`, åpne PR-er, issues og sprintstatus.
- Merge bare PR-er med godkjenning (APPROVED) og grønn CI, én om gangen, og sjekke mergebarhet på nytt mellom hver.
- Rette sprintstatus direkte på main etter gruppens mønster («docs: sprint status, X done (#N merged)»).

### Resultat
- Push var allerede gjort (`main` i sync med `origin/main` etter fetch).
- Merget med merge-commit:
  - #93 (cityDay-rutenett, ustabil test). Lukket #82 automatisk.
  - #96 (utilgjengelig primærknapp).
  - #98 (Story 4.3 del 1, rem og 200 % tekst). Lukket #97 automatisk.
- **#99 ble ikke merget.** Den fikk konflikt i `last_updated` etter #98. Jeg løste konflikten lokalt (beholdt 18:38) og kjørte `npm test`: 28 filer, 474 tester, alle grønne. Push ble avvist fordi Thomas Rothe pushet `3cf315a` (kontrastsjekk i e2e) kl. 18:59, etter godkjenningen kl. 18:53. Den godkjente versjonen var dermed ikke lenger HEAD. Jeg forkastet derfor min lokale merge-commit (`reset --hard origin/story-4-3-a11y-pass`) og rørte ikke grenen.
- Ikke merget fordi godkjenning mangler: #83 (CHANGES_REQUESTED, ny commit etter review) og #101 (ingen review). Utkastene #91, #94, #95 og #102 ble ikke rørt.
- `sprint-status.yaml`: 1.7 satt fra `review` til `done` (#73 er merget), og `last_updated` oppdatert. Commit `7aba947`, pushet til main. Øvrige statuser settes av de respektive PR-ene når de merges.

### Åpne punkter
- #99 må reviewes på nytt etter `3cf315a`, og konflikten i `last_updated` må løses før merge.
- #83 og #101 venter på review. Begge har nå konflikt i `sprint-status.yaml`.
- Strukturelt problem: alle PR-er endrer `last_updated` i `sprint-status.yaml`, så hver merge gir konflikt i de andre åpne PR-ene. Foreslått som issue, venter på brukerens godkjenning.
