# VoiceOver pass over the core, UJ-1 and the UJ-2 end (Story 4.3)

**Tested by:** Christian Storum, 2026-12-12, finished about 19:01, on his own iPhone (iOS 27.2.1) with Safari and VoiceOver. **Build:** the online edition of `main` (GitHub Pages, `4d4f494`; the game code is the same as `ff44b18`). **Evidence:** a screen recording kept by Christian, not in the repository.

**History:** an earlier run the same day was withdrawn by Christian because he filled in the sheet too quickly (`1890c39`, reverted in `2624cb8`). This is the new run, on a sheet with yes/no per point.

**Scope:** the VoiceOver pass in `accessibility-report.md`: Start, Map, route sheet, arrival card, City day, Day complete, Passport, closing a sheet with the escape gesture, Call home (UJ-2 in Rome with €20) and the Journey summary. On an iPhone with Safari, not a Mac. The Work screens were checked separately (`voiceover-work-2026-12-12.md`, #166).

The checklist was written by Claude Code from the app's accessibility tree (Playwright on `main` `ff44b18`); the results below are Christian's own, copied from his filled-in sheet.

## Outcome

| Point | Result | What happens |
|---|---|---|
| 1, 2a–c, 3, 4, 5a–b, 6a, 8a–b, 9, 10a–c | as expected | — |
| **6b** | **finding, fixed** | "Copenhagen stamp added to your passport" was read twice: in the visible eyebrow and in the headline's hidden text. Fixed in this PR (`1487c3a`): the eyebrow is hidden from screen readers on a first day. |
| **7a** | **not tested here; tested 2026-12-13, as expected** | Christian heard the passport button on the Map, but did not open the Passport itself (his answer, 2026-12-12). Tested in a separate run the next day: `voiceover-passport-2026-12-13.md`. |
| **7b** | **finding, known limitation** | The two-finger Z on a route sheet left the game for the Start screen, which offered "Continue journey" (his answer, 2026-12-12): Safari treats the gesture as browser Back. The same pattern as #151 (two Backs leave the game); autosave (6.1) kept the journey. Recorded on #151. |
| 2a, 9 (amounts) | VoiceOver/iPhone | Amounts were read in Norwegian ("1 500 euro") and "Money" in English. The page is `lang="en"`; iOS reads numbers and currency with the phone's language. Not a game defect. |
| Finding: no way out of a shift | by design | Answers are committed, and Back does nothing during a shift (EXPERIENCE → Back navigation; `ShiftScreen.test.tsx`). |

---

## Før du starter

- [X] Skjermopptak er valgfritt, men anbefales.
- [X] Velg **«New journey»** på startskjermen, så du starter på en ny reise.
- [X] iOS-versjon: 27.2.1

## Hva du skal høre

| #   | Steg                                                                                                                   | Forventet                                                                                                                                                  | Hørte du dette? (ja / nei + hva du hørte)                                                                                                          |
| --- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | **Startskjermen**                                                                                                | «WORLDBOUND: NOMAD, heading», så «Your name, optional, text field», så «New journey, button»                                                       | Sier bare Round trip og one way ticket når man trykker på Nomad<br />Så kom plutselig alt det som står. Heading number 1. etc                    |
| 2a  | **Kartet:** overskrift og status                                                                                 | «Map, heading», «Day 1 of 30, 30 days left», «€1,500, Money»                                                                                        | Map heading level 1. <br />Day 1 of 30. 30 days left. Sa 1.500 euro på norsk. sa Money på engelsk.                                               |
| 2b  | **Kartet:** pass-stripen                                                                                         | «Explorer passport, 0 of 5 stamps, button»                                                                                                               | Yes                                                                                                                                                  |
| 2c  | **Kartet:** byknappene                                                                                           | «Copenhagen from €70, button», «London from €150», …                                                                                                | ja, pop up button. "Dobbelklikk for å aktivere velgeren"London from 150 euros. pop up button. dialog pop up. dobbel klikk for å aktivere velgeren. |
| 3   | **Rutearket:** trykk på Copenhagen                                                                              | «Bergen → Copenhagen», hver måte med varighet og pris, f.eks. «Plane, 1 day · arrive Day 2, €140, radio button». Velg «Bus».                     | Yes. radio button."ikke avkrysset" 1/3. så 2/3. så 3/3                                                                                             |
| 4   | **Ankomstkortet** etter bussturen                                                                                | «Welcome to Copenhagen, heading», faktateksten, «Plan the day, button», «Just passing through, button»                                               | Yes. heading level 2. Alt virker som det skal.                                                                                                       |
| 5a  | **Bydagen:** severdighetene                                                                                      | «Tivoli Gardens, €20, button». Velg Tivoli.                                                                                                             | Yes.                                                                                                                                                 |
| 5b  | **Bydagen:** etter at du har valgt Tivoli                                                                        | Tivoli leses som valgt («selected» eller «Added»), og knappen nederst sier «End the day — €110»                                                    | Yes.                                                                                                                                                 |
| 6a  | **Dagen er fullført:** overskriften                                                                             | «Copenhagen, stamped. … 1 of 5, heading»                                                                                                                | Yes. heading level 1                                                                                                                                 |
| 6b  | **Dagen er fullført:** dobbel opplesning                                                                        | Sveip gjennom hele skjermen. Hørte du «Copenhagen stamp added to your passport» **bare én gang**?                                                | <br /> Hørte det 2 ganger.                                                                                                                         |
| 7a  | **Passet:** trykk «Back to the map», så pass-stripen                                                          | «Explorer passport, heading», fanene «Stamps 1» og «Album 1» (tab), «Copenhagen stamp», så «Slot 2, Empty, Next city day»                       | <br /> Hørte explorer passport 1/5 stamps copenhagen button.                                                                                       |
| 7b  | **Lukke med bevegelse:** åpne rutearket til en by, og lukk det med **to-finger-Z** (to fingre, tegn en Z) | Arket lukkes, og fokus kommer tilbake til byknappen du trykket på                                                                                         | Kom tilbake til startskjermen. usikker på om jeg gjorde riktig.                                                                                     |
| 8a  | **Roma med €20** (se oppskriften under)                                                                         | «Plan another day · €70» leses som utilgjengelig («dimmed»), og du hører «Not enough for a night here (you have €20)»                            | Yes                                                                                                                                                  |
| 8b  | **Call home-arket**                                                                                              | «This costs 7 days and one stamp. No money needed.», «Day 11 to 18», «Stamps 4 to 3 (Rome removed)», «Not now» og «Call home»                    | Yes. funker fint.                                                                                                                                    |
| 9   | **Oppsummeringen** etter Call home                                                                               | «Almost there., heading», «3 stamps, safely home.», «Goal not reached», «Called home», «17 days used of 30», «€20 left over», «New journey» | Yes. 20 euro ble sagt på norsk. ellers funket alt som det skal.                                                                                     |
| 10a | **Generelt:** ble noe lest **to ganger**?                                                                  | nei                                                                                                                                                        | Nei, ikke med mindre jeg trykket på det.                                                                                                            |
| 10b | **Generelt:** var noe **stumt** (VoiceOver sa ingenting)?                                                  | nei                                                                                                                                                        | Nei                                                                                                                                                  |
| 10c | **Generelt:** hoppet fokus **uventet** et annet sted?                                                      | nei                                                                                                                                                        | Nei                                                                                                                                                  |

## Oppskrift for steg 8–9 (UJ-2)

Spill denne delen **med VoiceOver av**, så går det fortere. Slå VoiceOver på igjen når du står i Roma med €20.

1. «New journey», så fly til **New York** (€350).
2. «Plan the day», så «End the day — €110». Gå tilbake til kartet, og ta **to bydager til** i New York med «Plan another day · €110».
3. Fly til **Paris** (€320), ta én bydag (€80).
4. Ta tog til **London** (€90), ta én bydag (€100).
5. Fly til **Rome** (€140), ta én bydag (€70).
6. Nå har du **Day 11 og €20**. Slå på VoiceOver og gjør punkt 8a.
7. Trykk «Call home» (punkt 8b), og velg «Call home» i arket (punkt 9).

## Funn

Skriv fritt. Skriv også om det gjelder **spillet** eller **VoiceOver/iPhone**.

- Når du arbeider et skiftet, kommer du deg ikke ut igjen før skiftet er ferdig.
- 

## Konklusjon

- [X] Alt som forventet → VoiceOver-runden i 4.3 er gjort
- [X] Funn som må rettes før frysen:nei
- [X] Funn som føres som kjent begrensning: Ingen exit under arbeid

Testet av: Christian Dato og tid (start–slutt): 12.12.26 klokken 19.01
