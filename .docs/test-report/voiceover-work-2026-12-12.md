# VoiceOver check of the Work screens (#166, Story 5.3)

**Tested by:** Christian Storum, 2026-12-12 at 13:30, on his own iPhone (iOS 27.2.1) with Safari and VoiceOver. **Build:** the online edition of `main` (GitHub Pages, `ff44b18`). **Evidence:** a screen recording kept by Christian, not in the repository (large binary, may show private notifications).

**Scope:** the Work screens only (#166): the shift question, the answers before and after a pick, the feedback, the progress dots, the quiz pictures and the Shift result, on the real Copenhagen questions. **Not in scope:** the VoiceOver pass over the core (UJ-1) in `accessibility-report.md`, done separately the same day (`voiceover-uj1-2026-12-12.md`).

The checklist was written by Claude Code from the code (the expected names) and an automatic axe check; the results, findings and conclusion below are Christian's own, copied from his filled-in sheet. Before the test, axe (Chromium, 375 px, light and dark) found one rule on the question screens and the Map: `label-content-name-mismatch` (WCAG 2.5.3); tracked in #190 as a known limitation (it affects voice control, not VoiceOver, which this check confirms).

---

## Før du starter

- [X] Slå på VoiceOver: Innstillinger → Tilgjengelighet → VoiceOver (eller si «Hei Siri, slå på VoiceOver»). Slå av på samme måte.
- [X] **Bevegelser:**
  - sveip til høyre: neste element;
  - sveip til venstre: forrige element;
  - dobbelttrykk: velg;
  - to fingre sveip opp: les hele siden.
- [X] Skjermopptak er valgfritt. Gjør det gjerne, for da har vi bevis på at testen er gjort.
- [X] Noter iOS-versjon: 27.2.1

## Kom fram til et skift

Start en reise. Reis til **Copenhagen** med buss (€70), velg «Plan the day», så «End the day — €90», så «Back to the map», så «Start a shift».

## Hva du skal høre

Fyll inn ✅ eller hva du faktisk hørte. «Forventet» er hentet fra koden.

| #  | Sted                                    | Forventet opplesning                                                                                                                                                     | Resultat |
| -- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| 1  | Kartet, knappen for skift               | «Start a shift»                                                                                                                                                        | yes      |
| 2  | Første spørsmål, overskriften        | spørsmålet leses som overskrift, f.eks. «What is Danish smørrebrød?, heading»                                                                                      | yes      |
| 3  | Prikkene for fremdrift                  | «Shift progress, list», så «Question 1: to come» osv.                                                                                                               | yes      |
| 4  | Svarknappene før du velger             | «A, Fried pork meatballs, button», så B, C og D                                                                                                                       | yes      |
| 5  | **Etter at du har valgt et svar** | VoiceOver skal **av seg selv** lese tilbakemeldingen, f.eks. «Not this time · +€0» og forklaringen                                                             | yes      |
| 6  | Svarknappene etter valg (feil svar)     | ditt svar: «…, your answer, wrong»; det riktige: «…, right answer»                                                                                                 | yes      |
| 7  | Svarknappene etter valg (riktig svar)   | «…, your answer, right answer»                                                                                                                                        | yes      |
| 8  | Prikkene etter et svar                  | «Question 1: right» eller «Question 1: missed»                                                                                                                       | yes      |
| 9  | Spørsmål 2 (Tivoli-bildet)            | bildet har et navn som beskriver det, ikke «image» alene                                                                                                               | yes      |
| 10 | Spørsmål 5 (hjortetegningen)          | «Line drawing of a spotted animal with broad antlers …»                                                                                                               | yes      |
| 11 | Knappen etter siste svar                | «See the shift result»                                                                                                                                                 | yes      |
| 12 | Skiftresultatet, rekkefølgen           | **først** overskriften «2 of 5 correct · +€48» (tallene varierer), **så** «Shift complete · Copenhagen», penger fra → til, dag fra → til, opphold | yes      |
| 13 | Skiftresultatet, til slutt              | «Work left in Copenhagen: …», så «Back to the map»                                                                                                                 | yes      |
| 14 | Generelt                                | ingenting leses dobbelt, ingen elementer er «stumme», fokus hopper ikke uventet                                                                                        | yes      |

**Merk til #12:** i koden står «Shift complete · Copenhagen» *før* overskriften. Hvis VoiceOver flytter fokus rett til overskriften, er det riktig. Hvis den starter på «Shift complete», noterer du det.

## Funn

Skriv fritt: hva du hørte, hvor, og om det var forvirrende.

- Mye bra opplesning. litt ivrig, vis man dobbeltapper, pluss at kontrollene blir uvant, fordi kontrollene på iphone skifter når man bruker iphone(dette er ikke noe å gjøre noe med, det er apple som har laget det sånn)
- Tekst høres veldig bra ut. utenom når den skal uttale særdanske ord i teksten som f.eks "Dyrehaven". naturlig nok. Dette går også bra.

## Konklusjon

- [X] Alt som forventet → #166 kan lukkes
- [ ] Funn som må rettes før frysen: ________
- [X] Funn som føres som kjent begrensning: Dansk uttale.

Testet av: Christian Dato og tid: 12.12.2026 klokken 13.30
