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

## 2026-11-29 kl. 23:00 — Albion812

### Oppgave
Christian syntes de nye tegningene var gode utkast, men at alle måtte «jobbes adskillig mer med». Etter flere runder valgte han **kjente gater** i stedet for stille bakgater («Kjente gater for alle 8»), og senere de opprinnelige fotoene fra Trastevere og Tokyo. Til slutt ba han Claude lage alle tegningene ferdig, la en subagent rette dem, og deretter gi ham tegningene til tilbakemelding.

### Plan
- **Oppskrift i tusjstil**, godkjent av Christian på Copenhagen:
  - rene streker og tydelige forskjeller i strektykkelse;
  - én lyskilde fra øvre venstre, med skygge som skravering i 45°;
  - vinduer med nisje og vinduskarm, og tekstur bare der den rammer inn en flate;
  - synlige tak, få men godt tegnede rekvisitter, ingenting som svever, og ingenting som ligger oppå noe det skulle stått bak.
- **Nye hjelpefunksjoner i `streetlib.py`:** `sash`, `shade`, `stones`, `bricks`, `citybike`, `quadpt` og `clip_hatch`.
- **Verktøy i scratchpad:**
  - et rutenett for å lese koordinater av fotoet;
  - et overlegg av tegningen på fotoet;
  - render i headless Chrome som CSS-maske, slik appen viser tegningen.
- **Valg av foto:** Christian valgte ett foto av en kjent gate per by fra Commons (`refs6/`). Copenhagen ble Amagertorv med Storkespringvandet. Paris beholdt Rue des Immeubles-Industriels, med gatekafeer lagt til, etter et forsøk på Montmartre. Christian syntes Montmartre bare var «OK», og den er lagret i scratchpad (`montmartre-saved/`).

### Resultat
- **Committet lokalt på `gh-106-street-drawings`, ikke pushet:**
  - `e7e02be` Copenhagen og Paris, første versjon i tusjstil;
  - `efed03f` London (mews);
  - `9596651` **Copenhagen: Amagertorv**, godkjent («vakkert»). Fotoene er av Jorge Láscar og Johan Wessman (Café Norden), og tegningen er CC BY-SA 4.0. Testen godtar nå både «after a photo by» og «after photos by»;
  - `da3244e` **Paris: Rue des Immeubles-Industriels med gatekafeer og parasoller**, godkjent. Fotoet er av Poulpy, og tegningen er CC BY-SA 4.0.
- **Ikke committet. Ferdig tegnet og rettet av subagenten, men ikke vurdert av Christian:**

  | By | Gate | Foto | Lisens på tegningen |
  |---|---|---|---|
  | London | Covent Garden | Derek Harper | CC BY-SA 4.0 |
  | Rome | Via della Scala, Trastevere | Jensens | CC0 |
  | Istanbul | İstiklal med trikken | Janderk1968 | CC BY-SA 4.0 |
  | New York | Greenwich Village | Kidfly182 | CC BY-SA 4.0 |
  | Tokyo | Kagurazaka | Daderot | CC0 |
  | Sydney | Argyle Street, The Rocks | Ymblanter | CC BY-SA 4.0 |

  Fotolinjen i hvert skript og `destinations.json` stemmer med hverandre.
- **To agenter samtidig:** en bakgrunnsagent startet av Claude-økten tegnet alle byene parallelt med hovedøkten, i samme worktree. Den brukte Trastevere-fotoet til Cossu for Rome og Yanaka for Tokyo, og skrev over Kagurazaka-tegningen. Hovedøkten hentet tilbake Via della Scala og Kagurazaka, slik Christian ønsket, og rettet krediteringen. London, Istanbul, New York og Sydney fra bakgrunnsagenten er beholdt.
- **Gjennomgang av subagenten** (`general-purpose`) for de seks byene:
  - London: lyktestolpen fjernet, kiosken flyttet inn på fortauet;
  - Rome: blomsterkasser og Vespa tegnet på nytt;
  - Istanbul: trikken tegnet på nytt på skinner, med strømavtaker;
  - New York: brannstigen tegnet på nytt;
  - Tokyo: lysboksen og gassrøret rettet, døroverbygningen festet til veggen;
  - Sydney: platantrærne tegnet på nytt.
  - Copenhagen og Paris er ikke endret.
- **Tester:** lint ok og `npm test` 530 av 530, kjørt av subagenten. Innholdstesten 120 av 120 er kjørt av hovedøkten etterpå.
- **Gjennomgangsside med alle åtte i lys og mørk modus** ligger i scratchpad: `/private/tmp/claude-501/-Users-christianstorum-Rammeverket-Worldbound/70566529-b23c-45fd-8d81-1134c316b75b/scratchpad/nfr8-v2/alle-8-gjennomgatt.html`.

### Åpne punkter
- Christian må vurdere London, Rome, Istanbul, New York, Tokyo og Sydney. Deretter committes de.
- Før push:
  - tabellen med kreditering i `public/assets/streets/README.md` og teksten i hoved-README må oppdateres til de nye fotoene;
  - spec-gh-106 må få en oppføring i endringsloggen om kjente gater;
  - kommentaren på #112 må rettes, siden lisenstallene er endret;
  - ny NFR-8-vurdering, der det skrives inn at kjente gater, Storkespringvandet og Sacré-Cœur-forsøket er valgt bevisst, og at EXPERIENCE.md sier «no landmark clichés»;
  - `main` må merges inn på nytt, fordi #91, #95, #105 og #109 er merget siden sist;
  - Thomas må reviewe på nytt.
- `curve()` i `streetlib.py` tolker relative SVG-kommandoer feil. Det bør enten avvises eller rettes.
- Ingen nye issues. Alt hører til #112.

## 2026-11-30 kl. 14:26 — Albion812

### Oppgave
Christian vurderte de seks nye tegningene og ga rettelser over flere runder. Han ville ha nye motiver for London, Roma og Sydney, og deretter alle åtte løftet til samme nivå. Han ba om at subagenter gjorde arbeidet etter tydelige instruksjoner, at hovedøkten kontrollerte resultatet, og at han så hver runde på en nettside. Til slutt: ta vare på prosessen i repoet, merge `main`, oppdatere dokumentasjonen, få ny NFR-8-godkjenning, pushe og be Thomas om ny review.

### Plan
- **Nye motiver:** fotoer fra Commons, valgt av Claude. London: James Street med telefonkiosken (Schlaier, PD). Roma: Via Condotti mot Spanske trapp (Edgar El, CC BY 3.0). Sydney: Hickson Road under Harbour Bridge (qwesy qwesy, CC BY 3.0). Claude tegnet utkast i ettpunktsperspektiv, og en subagent gikk over dem.
- **Rundene 3–5:** parallelle subagenter, hver med sine egne byskript. De fikk Christians tilbakemeldinger ordrett. Etter hver runde kjørte hovedøkten innholdstesten selv og laget en før/etter-side i Chrome.
- **Sikkerhetskopier** mellom rundene i scratchpad (`backup-v3`, `-v4`, `-v5`).
- Prosessbilder i repoet ble drøftet med Christian. Valget falt på ett kontaktark per runde pluss README, ikke alle mellombildene.

### Resultat
- **Rundene:**
  - **Runde 2:** nye motiver for London, Roma og Sydney. Christian: «Helt magisk. kjempebra.»
  - **Runde 3:** de åpne punktene ble løst. Istanbul, New York og Tokyo ble tegnet på nytt, og København og Paris fikk forsiktig finpuss.
  - **Runde 4:** tilbakemeldinger by for by. København ble bygget fra bunnen med flere sykler og Christiania-sykkel. Paris fikk tak, mat og kaféfronter. London fikk én kiosk, færre pullerter og veiviser med tekst tegnet som streker. Roma fikk Vespaer og fikk trapp og fontene detaljert. Istanbul fikk flagg og trikk, New York og Tokyo ble finpusset, og i Sydney ble parasollene i veien fjernet.
  - **Runde 5:** storker og fontene midt i bildet, og «christiania» på kassen. Paris fikk tilbake de gjennomgående balkongene. London fikk mindre skrift, og Roma står nå med to Vespaer. Trikken i Istanbul ble mer detaljert. New York fikk overgangsfelt og kumlokk. Christian: «Det ser bra ut.»
- **Rettet av hovedøkten:**
  - **Det tyrkiske flagget:** en foldelinje gikk gjennom halvmånen. Stjernen pekte også feil vei, med én spiss mot den løse enden. Begge deler er rettet og sjekket på zoom: én spiss opp mot halvmånen, to ned.
  - **Paris:** markisene ble fjernet av en subagent, og det ble meldt til Christian.
  - **Tokyo:** tegningen bruker nå fotoet friere. Kredittlinjen er beholdt.
- **Commits på `gh-106-street-drawings`:**
  - åtte by-commits: `12ab3bf`, `9f0f4b6`, `b180820`, `ee3243a`, `dbbcee9`, `50bff0a`, `2aac2ec`, `af9f36b`;
  - prosessmappen: `7f5f988`;
  - merge av `origin/main`: `370e44e`, uten konflikter;
  - dokumentasjon og NFR-8: `d2ee25d`.

  Lisensen for København er rettet fra CC0 til CC BY-SA 4.0, siden fotoet er CC BY 2.0. Seks tegninger er nå CC BY-SA 4.0, og to (London og Tokyo) er CC0.
- **NFR-8 godkjent av Christian 2026-11-30.** Begrunnelse for kjente gater: brukerne må føle at de er i byen de har kommet til, og den opprinnelige regelen ga åtte nokså like gater. Avviket er dokumentert i endringsloggen i spec-en. Den låste teksten er ikke endret.
- **Verifisert av hovedøkten etter mergen:** lint ren, 555/555 enhetstester, build OK og e2e 41/41.
- **Pushet** `ae31be4..d2ee25d`. PR #112 står på `d2ee25d` og er MERGEABLE. Kommentaren der ber Thomas om ny review: https://github.com/IBE160-2026/G113-rothe-storum/pull/112#issuecomment-7279857673

- **`curve()`-feilen er rettet i stedet for å bli en issue** (Christians valg): `curve()` gir nå `ValueError` når stien inneholder noe annet enn absolutte M/L/Q/C/Z-kommandoer og vanlige tall. Før ble relative kommandoer, buer og eksponenttall lest feil uten beskjed. Alle åtte SVG-ene genereres byte-identisk, og feilmeldingen er prøvd med `l`, `A` og `1e-05`. Commit `af68219`, pushet til #112 (`d2ee25d..af68219`).
- **Hovedmappen:** loggcommitene er lagt oppå `origin/main` med rebase og pushet (`8f3ba6d..643e029`).

### Åpne punkter
- Thomas må reviewe #112 på nytt før merge.
- Svakheter som subagentene selv har nevnt, og som Christian har akseptert:
  - storkene er små i appstørrelse;
  - pubskiltet i London er tomt;
  - pavevåpenet i Roma er bare små skjold;
  - himmelen i Tokyo er travel.
