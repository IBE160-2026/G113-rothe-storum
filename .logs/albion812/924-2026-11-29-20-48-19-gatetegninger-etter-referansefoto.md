# Gatetegninger etter referansefoto (#112, NFR-8)

## 2026-11-29 kl. 20:48 — Albion812

### Oppgave
Christian vurderte de åtte gatetegningene i #112 (NFR-8). Han mente de måtte bli betraktelig bedre, og helst lages etter samme oppskrift som tegningene av severdighetene på Polaroidene. Han valgte å holde #112 åpen og tegne dem på nytt der, og godkjente ett referansefoto per by fra Wikimedia Commons. Da planen med åtte punkter var klar, sa han: «Sett igang med alle punktene».

### Plan
- Arbeidet ble gjort i worktreen `Worldbound-gh-106` (branchen `gh-106-street-drawings`), og alt fulgte planen med åtte punkter:
  1. NFR-8 dokumenteres som «ikke godkjent», med en kommentar på #112.
  2. `main` merges inn.
  3. `lib.py` gjøres generell.
  4. Testen tillater fyll bare inne i `<mask>`.
  5. Ett skript per by.
  6. Kreditering etter AD-7.
  7. Tegningene lages, og oversikten vises til Christian før push.
  8. Lint, tester, build og e2e kjøres.
- Fotoene ble lastet ned på nytt i 1000–1280 px fra Commons-API-et til scratchpad (`refs-final/`), sammen med tittel, fotograf og lisens. Tegningene ble sjekket som CSS-maske i Chrome headless, slik `ArrivalSheet` bruker dem.

### Resultat
- **NFR-8 ikke godkjent:** dette er skrevet inn i `public/assets/streets/README.md` (`ae31be4`, pushet), og kommentaren er postet på [#112](https://github.com/IBE160-2026/G113-rothe-storum/pull/112#issuecomment-7256568433).
  - Kommentaren sier at seks tegninger blir CC BY-SA 4.0 og to CC0. Det er feil: Tokyo-fotoet ble byttet til et CC0-foto, så riktig er fem og tre. Det rettes i neste kommentar og står i specen.
- **`main` merget inn** (`cd16041`): bare `deferred-work.md` hadde konflikt, og begge sidene ble beholdt. `EXPECTED_ROWS` og `MapScreen` ble merget uten konflikt. 527 av 527 tester er grønne.
- **Tegningene på nytt** (`116195e`, bare lokalt):
  - **`tools/sight-drawings/lib.py`:** `D(width, height, scale)` og `save(d, name, out)`. Når de 16 severdighetene tegnes på nytt, blir de byte for byte like.
  - **`tools/street-drawings/`:** `streetlib.py` har perspektiv med ett forsvinningspunkt, brostein og hjelpefunksjoner for koordinatene i fotoet. Det er ett skript per by med fotolinjen øverst, og `streets.py` er slettet.
    - Personer, tekst, skilt, bilnumre og flagg er utelatt. Bar-skiltet i Tokyo er tegnet som en tom lysboks.
  - **`destinations.json`, typen, skjemaet og testdataene:** `streetSource`, `streetAuthor` og `streetLicence` er lagt til.
    - CC BY-SA 4.0: Copenhagen, Paris, London, Istanbul og Sydney.
    - CC0 1.0: Rome, New York og Tokyo.
  - **`content.test.ts`:**
    - fyll er bare lov inne i `<mask>`, og der bare `#fff` og `#000`;
    - bare `url(#m…)` er tillatt;
    - hver figur skal ligge i en gruppe med `fill="none"` og `currentColor`;
    - det er en ny test for kreditering, som sjekker at fotolinjen står øverst i skriptet;
    - to nye negative tester.
    - **Mutasjonssjekk:** både et synlig fyll og en ekstern `url()` får testen til å feile, og filen ble satt tilbake etterpå.
  - **README-ene:** tabellen med kreditering ligger i README for gatetegningene, og hoved-README og README for verktøyet er oppdatert. Specen for gh-106 har fått en oppføring i endringsloggen og har nå status `in-review`.
- **Verifisert lokalt:**
  - `npm run lint` ok;
  - `npm test` 530 av 530;
  - `npm run build` ok;
  - e2e (`PW_CHANNEL=chrome`) 20 av 20.
  - **Skjermbilder** av ankomstkortet for Copenhagen på 375 × 812, i lys og mørk modus: bare strekene vises, og gaten ligger over arket.
- **Oversikten** for den nye NFR-8-vurderingen ligger i scratchpad (`nfr8-v2/index.html`), med foto og tegning i lys og mørk modus. Den er åpnet i Chrome.

### Åpne punkter
- Christian gjør en ny NFR-8-vurdering av de nye tegningene før `116195e` og `cd16041` pushes. Tokyo og Sydney er grovest og kan trenge en ny runde.
- Etter push: Thomas må reviewe #112 på nytt, og lisenstallet i kommentaren på #112 må rettes.
- Ingen nye issues. Punktene hører til #112.
