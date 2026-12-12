# VoiceOver pass over the core, UJ-1 and the UJ-2 end (Story 4.3)

**Tested by:** Christian Storum, 2026-12-12, about 13:45–14:00, on his own iPhone (iOS 27.2.1) with Safari and VoiceOver. **Build:** the online edition of `main` (GitHub Pages, `ff44b18`). **Evidence:** a screen recording kept by Christian, not in the repository.

**Scope:** the VoiceOver pass in `accessibility-report.md` (Story 4.3): Start, Map, route sheet, arrival card, City day, Day complete, Passport, closing a sheet with the escape gesture, Call home (UJ-2 in Rome with €20) and the Journey summary. On an iPhone with Safari, not a Mac. The Work screens were checked separately (`voiceover-work-2026-12-12.md`, #166).

The checklist was written by Claude Code from the app's accessibility tree (Playwright on `main` `ff44b18`); the results below are Christian's own, copied from his filled-in sheet.

**Christian's answers to Claude's follow-up questions** (the sheet left them open, 2026-12-12):
- 6a: the text was **not** read twice; "yes" means as expected.
- 10 (general): yes, nothing read twice or silent, and focus did not jump.
- The finding "stress with VoiceOver and buttons that change" is about VoiceOver on the iPhone (Apple's behaviour), not the game.
- Tested by Christian, 2026-12-12, about 13:45–14:00.

---

## Før du starter

- [X] Skjermopptak er valgfritt, men anbefales. Da har vi bevis på at testen er gjort.
- [X] Start med en **ny reise**. Har du en reise fra forrige test, velger du «New journey» på startskjermen.
- [X] Noter iOS-versjon: 27.2.1

## Hva du skal høre

Fyll inn «yes» eller hva du faktisk hørte. «Forventet» er hentet fra appen, lest av et skript 12.12.

| #  | Steg                                                                                                                   | Forventet opplesning                                                                                                                                       | Resultat |
| -- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| 1  | **Startskjermen:** overskrift, navnefeltet, knappen                                                              | «WORLDBOUND: NOMAD, heading», så «Your name, optional, text field», så «New journey, button»                                                       | yes      |
| 2a | **Kartet:** overskrift og status                                                                                 | «Map, heading», «Day 1 of 30, 30 days left», «€1,500, Money»                                                                                        | yes      |
| 2b | **Kartet:** pass-stripen                                                                                         | «Explorer passport, 0 of 5 stamps, button»                                                                                                               | yes      |
| 2c | **Kartet:** byknappene                                                                                           | «Copenhagen from €70, button», «London from €150», …                                                                                                | yes      |
| 3  | **Rutearket:** trykk på Copenhagen                                                                              | «Bergen → Copenhagen», hver måte med varighet og pris, f.eks. «Plane, 1 day · arrive Day 2, €140, radio button». Velg «Bus».                     | yes      |
| 4  | **Ankomstkortet** etter bussturen                                                                                | «Welcome to Copenhagen, heading», faktateksten, «Plan the day, button», «Just passing through, button»                                               | yes      |
| 5a | **Bydagen:** severdighetene                                                                                      | «Tivoli Gardens, €20, button» (og at den sier at den kan legges til). Velg Tivoli.                                                                      | yes      |
| 5b | **Bydagen:** etter at du har valgt                                                                               | Tivoli sier at den er valgt («selected» eller «Added»), og knappen nederst sier «End the day — €110»                                               | yes      |
| 6a | **Dagen er fullført**                                                                                           | «Copenhagen, stamped. … 1 of 5», heading. **Lytt etter:** blir «Copenhagen stamp added to your passport» lest **to ganger**?              | yes      |
| 6b | **Passet:** trykk «Back to the map», så pass-stripen                                                          | «Explorer passport, heading», fanene «Stamps 1» og «Album 1» (tab), «Copenhagen stamp», så «Slot 2, Empty, Next city day»                       | yes      |
| 7  | **Lukke med bevegelse:** åpne rutearket til en by, og lukk det med **to-finger-Z** (to fingre, tegn en Z) | arket lukkes, og fokus kommer tilbake til byknappen du trykket på                                                                                         | yes      |
| 8  | **Call home** (se oppskriften under)                                                                             | «This costs 7 days and one stamp. No money needed.», «Day 11 to 18», «Stamps 4 to 3 (Rome removed)», «Not now» og «Call home»                    | yes      |
| 9  | **Oppsummeringen** etter Call home                                                                               | «Almost there., heading», «3 stamps, safely home.», «Goal not reached», «Called home», «17 days used of 30», «€20 left over», «New journey» | yes      |
| 10 | **Generelt**                                                                                                     | ingenting leses dobbelt, ingenting er «stumt», fokus hopper ikke uventet                                                                                 |          |

## Oppskrift for steg 8–9 (UJ-2)

Spill denne delen **med VoiceOver av**, så går det fortere. Slå VoiceOver på igjen når du står i Roma med €20.

1. «New journey», så fly til **New York** (€350).
2. «Plan the day», så «End the day — €110». Gå tilbake til kartet, og ta **to bydager til** i New York med «Plan another day · €110».
3. Fly til **Paris** (€320), ta én bydag (€80).
4. Ta tog til **London** (€90), ta én bydag (€100).
5. Fly til **Rome** (€140), ta én bydag (€70).
6. Nå har du **Day 11 og €20**. Slå på VoiceOver, og test at «Plan another day · €70» leses som utilgjengelig (dimmed), og at du hører «Not enough for a night here (you have €20)».
7. Trykk «Call home». Da er du på steg 8. Velg «Call home» i arket, så kommer du til steg 9.

## Funn

Skriv fritt: hva du hørte, hvor, og om det var forvirrende.

- Alt funker og blir lest opp. Stress med voiceover og knapper som forandrer seg
- 

## Konklusjon

- [X] Alt som forventet → VoiceOver-runden i 4.3 er gjort
- [ ] Funn som må rettes før frysen: ________
- [ ] Funn som føres som kjent begrensning: ________

Testet av: ______ Dato og tid: ______
