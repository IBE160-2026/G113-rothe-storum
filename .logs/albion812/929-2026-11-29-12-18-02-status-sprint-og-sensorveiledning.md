# Status mot sprint-planen og sensorveiledningen

## 2026-11-29 kl. 12:18 — Albion812

### Oppgave
Christian ville vite hvordan vi ligger an mot sprint-planen og mot sensorveiledningen for del 1, og hva som skal til for A på kriterium 5 (kodekvalitet og arkitektur). Han ba også om at åpne PR-er blir sjekket hvert 20. minutt mens Thomas reviewer.

### Plan
- Les `sprint-plan.md` og `sprint-status.yaml`, og sammenlign med åpne og merget PR-er.
- Les `sensorveiledning-ibe160-del1.txt`, og hent fakta fra repoet: commits per uke og forfatter, PR-er, issues, logger, `.gitignore`, sporede filer og tester. Kjør `npm run lint`, `npm test` og `npm run build` på `main` (`6a96234`).
- For kriterium 5: stikkprøv koden mot ARCHITECTURE-SPINE (AD-1, AD-3, AD-8, AD-9, mappetreet).

### Resultat
- **Overvåking:** en cron-jobb i økten (`2dd88ccd`, `*/20 * * * *`) sjekker aktivitet fra Thomas på PR-ene. Den er bare lesende. Første sjekk fant ingen endring siden reviewene på #105 og #95.
- **Sprint-planen:** S2 slutter i dag, men målet om en hel reise fra start til oppsummering er ikke nådd på `main`. 2.3–3.3 ligger i åpne PR-er (#112, #91, #124, #114, #101). Mye av S3 er allerede startet (#95, #105, #109, #102). Christian og Thomas satser på å merge S2 i dag. Derfor er det ikke skrevet inn noe avvik i `sprint-plan.md`. Playtesten 3.–5. desember krever at #91, #114 og #101 er merget.
- **Sensorveiledningen** (Claudes skjønn, ikke en offisiell vurdering):
  - **Karakterer nå:** B, C, B, B, B, B, A for kriterium 1–7. Det gir omtrent 3,85, som er B. Med S2 merget, playtesten gjennomført og README testet på en ren maskin er omtrent 4,5–4,7 (A) mulig.
  - **Bekreftet på `main`:** lint OK, 494 av 494 tester grønne (32 filer), build OK. E2e ble ikke kjørt lokalt.
  - **Hovedrisiko:** 311 av 390 commits er fra uke 47–48. Veiledningen kaller det et varseltegn når commits samles rett før fristen. Det motvirkes med jevn aktivitet frem til 15. desember.
- **Kriterium 5:** første anslag (B, med B som det høyeste) **ble rettet** etter stikkprøven til nær A.
  - **Det som holder:** AD-1, AD-3, AD-8 og AD-9 holder i koden. Lint og Prettier kjøres i CI, TypeScript er `strict`, og det finnes ingen TODO, `any` eller `eslint-disable` i `src/`.
  - **Det som gjenstår:** mappetreet i spine mangler `days.ts`, `journey.ts`, `app/content.tsx` og `ui/hooks/`. To filer ligger løst i roten av `ui/`, `sheets/.gitkeep` er overflødig, og e2e-hjelpefunksjonene finnes i flere kopier. #101 sletter `TemporaryJourneyEnd`.
- **Issue #125 er opprettet** og tildelt Christian, etter at han godkjente teksten: «Kodekvalitet: oppdater mappetreet i ARCHITECTURE-SPINE og rydd etter S2». Det var ingen duplikater. Det nærmeste var #35, som er lukket.

### Åpne punkter
- #125: mappetreet i spine og rydding etter S2 (Christian).
