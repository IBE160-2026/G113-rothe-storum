# VoiceOver pass over the Passport (Story 4.3, point 7a)

**Tested by:** Christian Storum, 2026-12-13, about 08:12, on his own iPhone (iOS 27.2.1) with Safari and VoiceOver. **Build:** the online edition of `main` (GitHub Pages, `0f1a0f1`).

**Why:** in the UJ-1 pass on 2026-12-12 (`voiceover-uj1-2026-12-12.md`) the Passport screen itself was not opened, so point 7a was **not tested**. This run covers it: opening the Passport from the strip on the Map, the header, the Stamps and Album tabs, opening and closing an album photo, and going back to the Map.

The checklist was written by Claude Code from the accessibility tree of the online edition (Playwright, iPhone 13 viewport, 2026-12-13). The results below are Christian's own, copied from his filled-in sheet.

## Outcome

| Point | Result | What happens |
|---|---|---|
| 1, 2, 3, 5a–c, 6a, 6c, 6d, 7, 8a–c | as expected | Focus lands on the "Explorer passport" heading on opening and returns to the passport strip on the Map. |
| 4 | as expected | Christian heard "Marker, stamps 1 tab". He confirmed (2026-12-13) that "Marker" is the Norwegian iOS word for "selected". |
| 6b | as expected (checklist corrected) | The fact text is not read on the album card. **The sheet's expectation was wrong, not the game:** the card's accessible name ("Tivoli Gardens, Copenhagen, Day 3") replaces its content, so VoiceOver reads only the name. Claude misread the Playwright snapshot, which lists the content as well. The fact is read when the photo is opened (6c). |

**Conclusion (Christian):** everything as expected; no findings to fix and no known limitations. With this, the VoiceOver pass in Story 4.3 is complete.

---

## Før du starter

- [ ] Skjermopptak er valgfritt.
- [X] Åpne Pages-lenken i Safari på iPhonen.
- [X] Velg **«New journey»** og **«Let's go»**.
- [X] Spill **med VoiceOver av** fram til kartet etter første bydag: buss til **Copenhagen**, så «Plan the day», **Tivoli Gardens** og «End the day». Trykk **«Back to the map»**.
- [X] Slå på VoiceOver.

- iOS-versjon: 27.2.1

## Hva du skal høre

| #  | Steg                                                              | Forventet                                                                                                                                      | Hørte du dette? (ja / nei + hva du hørte)                    |
| -- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| 1  | **Kartet:** finn pass-stripen                               | «Explorer passport, 1 of 5 stamps: Copenhagen, button»                                                                                       | yes                                                            |
| 2  | **Åpne passet:** dobbelttrykk på pass-stripen             | Fokus lander på overskriften: «Explorer passport, heading level 1»                                                                          | yes                                                            |
| 3  | **Toppen av passet:** sveip bakover og så fremover         | «Map, button», «Day 4 of 30 · €1,320», «Traveller» (eller navnet ditt), «Stamps 1/5», «Collect 5 and get home to Bergen by Day 30» | <br /> Alt funker når du trykker på det.                    |
| 4  | **Fanene**                                                  | «Stamps 1, tab, selected» (eller «valgt»), så «Album 1, tab»                                                                            | Marker, stamps 1 tab.                                          |
| 5a | **Stamps-siden**                                            | «Stamps, heading level 2», «4 to go», så «Copenhagen stamp, image» og «Copenhagen Day 3»                                              | Yes                                                            |
| 5b | **Tomme plasser**                                           | «Slot 2, image», «Empty Next city day», så «Slot 3, image», «Empty» … til og med Slot 5                                              | Yes                                                            |
| 5c | **Regelteksten** nederst                                    | «Every new city gives one stamp. Spend a full day there to get it. …»                                                                       | Yes                                                            |
| 6a | **Bytt fane:** dobbelttrykk på «Album 1»                 | «Album 1» leses som valgt. Så «Album, heading level 2», «1 photo · one per sight»                                                      | <br /> Yes                                                     |
| 6b | **Albumbildet**                                             | «Tivoli Gardens, Copenhagen, Day 3, button», så faktateksten om Tivoli. Deretter «Your next photo goes here» og hjelpeteksten             | yes. <br />Det leses ikke opp faktateksten i dette vinduet.  |
| 6c | **Åpne bildet:** dobbelttrykk på Tivoli                   | Et ark åpnes, og fokus står på «Tivoli Gardens, heading level 2». Så «Copenhagen · Day 3» og faktateksten. «Close, button» øverst  | Yes                                                            |
| 6d | **Lukk arket** med «Close»                                | Arket lukkes, og fokus kommer tilbake til Tivoli-bildet                                                                                        | Yes                                                            |
| 7  | **Tilbake:** dobbelttrykk på «Map» øverst               | Du er på kartet, og fokus står på pass-stripen («Explorer passport, 1 of 5 stamps: Copenhagen»)                                           | Yes                                                            |
| 8a | **Generelt:** ble noe lest **to ganger**?             | nei                                                                                                                                            | nei                                                            |
| 8b | **Generelt:** var noe **stumt**?                      | nei                                                                                                                                            | Nei                                                            |
| 8c | **Generelt:** hoppet fokus **uventet** et annet sted? | nei                                                                                                                                            | Nei                                                            |

Ikke bruk to-finger-Z for å lukke eller gå tilbake. Det ble testet i går (7b, #151), og Safari tolker bevegelsen som nettleserens Back.

## Funn

Skriv fritt. Skriv også om det gjelder **spillet** eller **VoiceOver/iPhone**.

## Konklusjon

- [X] Alt som forventet → 7a er gjort, og 4.3 kan settes til done
- [X] Funn som må rettes før frysen:Ingen
- [X] Funn som føres som kjent begrensning:Ingen

Testet av: Christian Dato og tid (start–slutt): 13.12. klokken 08.12
