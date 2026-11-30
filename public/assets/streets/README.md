# Street drawings

The 8 SVG line drawings behind the Arrival fact card, one per destination
(`{destId}.svg`, referenced by `streetDrawing` in `content/destinations.json`).
EXPERIENCE.md → Content Assets → "Street drawing"; issue #106, Story 2.3.

|                 |                                                                                                                                                        |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Author          | Claude (AI), Claude Code (Opus 5.5) on Christian's instruction, 2026-11-29, after reference photos                                                     |
| Licence         | Per drawing, as for the sight drawings: CC BY-SA 4.0 after a CC BY or CC BY-SA photo, CC0 1.0 after a public-domain or CC0 photo (see the table below) |
| Style reference | The sight drawings in `public/assets/sights/` (`tools/sight-drawings/lib.py`)                                                                          |
| NFR-8 review    | Christian, before merge (no people, no stereotypes; famous streets chosen on purpose, see below)                                                       |

## NFR-8 review

**2026-11-29, Christian: not approved.** The drawings contain no people,
stereotypes or landmark clichés, but they are too simple and too far from the
quality of the sight drawings. They are to be redrawn the same way as the
Polaroids: after a reference photo from Wikimedia Commons, with the shared
`tools/sight-drawings/lib.py` (depth layers, hatching, line weights), and
credited per drawing (AD-7). Christian approved the eight reference photos the
same day. A new NFR-8 review follows when the redrawn files are in this PR.

**2026-11-30, Christian: approved.**
The eight drawings contain no people and no stereotyped depictions. Unlike the
first set, they deliberately show each city's best-known streets and landmarks
(the Stork Fountain on Strøget, Covent Garden with a K6 kiosk, the Spanish
Steps, İstiklal Avenue's tram, the Harbour Bridge and others). Christian chose this on 2026-11-29: players must feel that they really are in the city they have arrived in, and with the original rule the result was eight fairly similar streets. It departs from EXPERIENCE's "no landmark clichés" for this asset. The
landmarks are drawn as places, not as caricatures, and the flags (Turkish,
Australian) were checked for correct motif and orientation. The review rounds
are documented in
[`.docs/implementation-artifacts/gh-106-process/`](../../../.docs/implementation-artifacts/gh-106-process/README.md).

## How they were made

Claude wrote one script per street in [`tools/street-drawings/`](../../../tools/street-drawings/), on top of
the shared helpers for the sight drawings, and review subagents reworked them over
five rounds of Christian's feedback. Each script lays its street out after the
reference photo in one-point perspective (depths in metres), drawn far to near
with one layer per building or prop. The photo sets the scene; the drawing need
not match it exactly. People, cars and number plates are left out. The only
lettering is the London fingerpost ("COVENT GARDEN", "SOHO", "BIG BEN") and
"christiania" on the Copenhagen cargo bike, drawn as stroked letters. Each file is
plain line art:

- `viewBox="0 0 375 520"`, transparent background. The photo fills the width at
  the top, so the street shows above the sheet.
- Strokes in `currentColor` inside `<g fill="none" stroke="currentColor">`
  groups, with the same theme `<style>` block as the sight drawings as the first
  child (the copy of `--color-ink`, light and dark).
- Fills only inside `<mask>` elements, which hide the lines behind a nearer
  layer (a tree, a car, a house in front) and never paint themselves.
- No `<text>`, `<script>`, `<image>`, `<use>`, `<foreignObject>` or remote
  references.

`ArrivalSheet` uses the file as a CSS mask filled with `--color-ink`, so only
the strokes' shape counts and the drawing follows the theme.
`tests/content/content.test.ts` checks the file set, these rules and the
credits.

## Subjects and credits

Each city's best-known street or square (see the NFR-8 review above). Each
destination records the photo page as `streetSource`, `"Claude (AI), after a
photo by …"` as `streetAuthor`, and the drawing's `streetLicence` in
`content/destinations.json`. Six drawings are CC BY-SA 4.0 and two (London,
Tokyo, after public-domain or CC0 photos) are CC0 1.0.

| File             | Street                                                    | Reference photo (Wikimedia Commons)                                                                                                                                                                                                                                      | Photographer                               | Photo licence | Drawing licence |
| ---------------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------ | ------------- | --------------- |
| `copenhagen.svg` | Amagertorv on Strøget, the Stork Fountain and Café Norden | [Amagertorv (37848125536).jpg](<https://commons.wikimedia.org/wiki/File:Amagertorv_(37848125536).jpg>), detail: [20190520 Cafe Norden Kopenhamn 0009 (47933993316).jpg](<https://commons.wikimedia.org/wiki/File:20190520_Cafe_Norden_Kopenhamn_0009_(47933993316).jpg>) | Jorge Láscar; Johan Wessman / News Øresund | CC BY 2.0     | CC BY-SA 4.0    |
| `paris.svg`      | Rue des Immeubles-Industriels with café terraces          | [Rue des Immeubles-Industriels, Paris, Looking South.jpg](https://commons.wikimedia.org/wiki/File:Rue_des_Immeubles-Industriels,_Paris,_Looking_South.jpg)                                                                                                               | Poulpy                                     | CC BY-SA 3.0  | CC BY-SA 4.0    |
| `london.svg`     | James Street, Covent Garden                               | [James Street view from Covent Garden1.jpg](https://commons.wikimedia.org/wiki/File:James_Street_view_from_Covent_Garden1.jpg)                                                                                                                                           | Schlaier                                   | Public domain | CC0 1.0         |
| `rome.svg`       | Via dei Condotti to the Spanish Steps                     | [Rom – Via die Condotti - Piazza di Spagna - Santa Trinità dei Monti - panoramio.jpg](https://commons.wikimedia.org/wiki/File:Rom_%E2%80%93_Via_die_Condotti_-_Piazza_di_Spagna_-_Santa_Trinit%C3%A0_dei_Monti_-_panoramio.jpg)                                          | Edgar El                                   | CC BY 3.0     | CC BY-SA 4.0    |
| `istanbul.svg`   | İstiklal Avenue with the nostalgic tram                   | [Nostalgic tram on Istiklal Avenue in Istanbul.jpg](https://commons.wikimedia.org/wiki/File:Nostalgic_tram_on_Istiklal_Avenue_in_Istanbul.jpg)                                                                                                                           | Janderk1968                                | CC BY-SA 3.0  | CC BY-SA 4.0    |
| `new-york.svg`   | A Greenwich Village side street                           | [Greenwich Village March 2025 112.jpg](https://commons.wikimedia.org/wiki/File:Greenwich_Village_March_2025_112.jpg)                                                                                                                                                     | Kidfly182                                  | CC BY 4.0     | CC BY-SA 4.0    |
| `tokyo.svg`      | A Kagurazaka lane                                         | [Evening view - Kagurazaka, Tokyo - DSC04447.jpg](https://commons.wikimedia.org/wiki/File:Evening_view_-_Kagurazaka,_Tokyo_-_DSC04447.jpg)                                                                                                                               | Daderot                                    | CC0           | CC0 1.0         |
| `sydney.svg`     | Hickson Road under the Harbour Bridge, The Rocks          | [Sydney Harbour Bridge - panoramio (15).jpg](<https://commons.wikimedia.org/wiki/File:Sydney_Harbour_Bridge_-_panoramio_(15).jpg>)                                                                                                                                       | qwesy qwesy                                | CC BY 3.0     | CC BY-SA 4.0    |
