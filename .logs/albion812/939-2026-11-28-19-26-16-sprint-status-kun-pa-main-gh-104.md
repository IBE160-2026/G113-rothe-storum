# Sprint-status kun på main (#104)

## 2026-11-28 kl. 19:26 — Albion812

### Oppgave
Startet med `/bmad-help` for å se hvor prosjektet står. Anbefalingen var å fikse #104 før de klare PR-ene merges: `last_updated` i `sprint-status.yaml` gir mergekonflikt i alle åpne PR-er. Brukeren godkjente steg 1–5 i forslaget («ja, kjør steg 1–5»).

### Plan
- Undersøkte hvor `last_updated` skrives. `bmad-build` gjør det i `sync-sprint-status.md`, og `bmad-code-review` i `step-04-present.md`. Skillfilene overskrives ved BMAD-oppdatering, så regelen må ligge i `_bmad/custom/<skill>.toml`.
- Sammenlignet hver åpen PR med `origin/main`. Resultat: forslaget i #104 (bare droppe `last_updated`) holder ikke. Naboliner gir også konflikt, f.eks. `3-2` i #94 og `3-3` i #101. Strammet derfor inn regelen: PR-grener rører ikke fila i det hele tatt, og status settes på `main` etter merge.
- Arbeidet ble gjort i et eget worktree, `.claude/worktrees/gh-104-sprint-status-on-main`, på grenen `gh-104-sprint-status-on-main` fra `origin/main`.

### Resultat
- Commit `5d0e8ec` (Closes #104):
  - `_bmad/custom/bmad-build.toml` og `_bmad/custom/bmad-code-review.toml`: `persistent_facts` med regelen.
  - `.docs/implementation-artifacts/sprint-status.yaml`: regelen som kommentar i WORKFLOW NOTES.
  - `README.md`: kort avsnitt under Arbeidsdeling.
- Verifisert:
  - `resolve_customization.py` for begge skillene gir regelen i `persistent_facts`.
  - `prettier --check` på README og sprint-status er grønn.
- Ikke kjørt: eslint og testene. Endringen gjelder bare dokumentasjon og konfig, ingen kode.
- Avveining: `in-progress`/`review` vises ikke lenger på `main` underveis, bare `done` etter merge. Åpne PR-er viser hva som pågår.

### Åpne punkter
- Ingen nye issues. Åpne PR-er (#83, #101, #102, #94, #95, #91) bør fjerne sine `sprint-status.yaml`-endringer ved neste rebase. Dette står i PR-beskrivelsen.

## 2026-11-28 kl. 19:33 — Albion812

### Oppgave
#83 (Story 2.3) ble merget mens #104 ble laget. Brukeren ba om at 2.3 merkes som done på `main` («ja, merk 2.3 som done på main»). Dette er første bruk av den nye regelen.

### Plan
- Bruker samme worktree, men løsrevet på `origin/main`, slik at hovedmappen ikke røres.
- Endrer bare story-linja og `last_updated`, committer og pusher `HEAD:main`.
- Bytter tilbake til grenen `gh-104-sprint-status-on-main`.

### Resultat
- Commit `0e737b9` «docs: sprint status, 2.3 done (#83 merged)» er pushet til `main` (`b5764f6..0e737b9`).
- Endret: `2-3-arrival-fact-card-ui: in-progress → done`, og `last_updated` satt til 11-28-2026 19:32.
- #104-grenen er pushet. Brukeren kjørte `git push` selv, fordi auto-modus blokkerte pushen.

### Åpne punkter
- Ingen.
