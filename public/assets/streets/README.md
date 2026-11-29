# Street drawings

The 8 SVG line drawings behind the Arrival fact card, one per destination
(`{destId}.svg`, referenced by `streetDrawing` in `content/destinations.json`).
EXPERIENCE.md → Content Assets → "Street drawing"; issue #106, Story 2.3.

|                 |                                                                                                                                                        |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Author          | Claude (AI), Claude Code (Opus 5.5) on Christian's instruction, 2026-11-29, after reference photos                                                     |
| Licence         | Per drawing, as for the sight drawings: CC BY-SA 4.0 after a CC BY or CC BY-SA photo, CC0 1.0 after a public-domain or CC0 photo (see the table below) |
| Style reference | The sight drawings in `public/assets/sights/` (`tools/sight-drawings/lib.py`)                                                                          |
| NFR-8 review    | Christian, before merge (no people, no stereotypes, no landmark clichés)                                                                               |

## NFR-8 review

**2026-11-29, Christian: not approved.** The drawings contain no people,
stereotypes or landmark clichés, but they are too simple and too far from the
quality of the sight drawings. They are to be redrawn the same way as the
Polaroids: after a reference photo from Wikimedia Commons, with the shared
`tools/sight-drawings/lib.py` (depth layers, hatching, line weights), and
credited per drawing (AD-7). Christian approved the eight reference photos the
same day. A new NFR-8 review follows when the redrawn files are in this PR.

## How they were made

Claude wrote one script per street in [`tools/street-drawings/`](../../../tools/street-drawings/), on top of
the shared helpers for the sight drawings. Each script traces its reference photo:
walls, windows, roofs, pavements and street furniture, in the photo's own
perspective. People, lettering, number plates and flags are left out. Each file is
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

Ordinary streets, no landmarks. Each destination records the photo page as
`streetSource`, `"Claude (AI), after a photo by …"` as `streetAuthor`, and the
drawing's `streetLicence` in `content/destinations.json`.

| File             | Street                               | Reference photo (Wikimedia Commons)                                                                                                                                              | Photographer       | Photo licence | Drawing licence |
| ---------------- | ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ------------- | --------------- |
| `copenhagen.svg` | Magstræde, a cobbled lane with bikes | [Magstræde, Copenhagen.jpg](https://commons.wikimedia.org/wiki/File:Magstr%C3%A6de,_Copenhagen.jpg)                                                                              | Mark Jensen        | CC BY-SA 2.0  | CC BY-SA 4.0    |
| `paris.svg`      | Rue des Immeubles-Industriels        | [Rue des Immeubles-Industriels, Paris, Looking South.jpg](https://commons.wikimedia.org/wiki/File:Rue_des_Immeubles-Industriels,_Paris,_Looking_South.jpg)                       | Poulpy             | CC BY-SA 3.0  | CC BY-SA 4.0    |
| `london.svg`     | Lancaster Mews, Paddington           | [Lancaster Mews, Paddington.jpg](https://commons.wikimedia.org/wiki/File:Lancaster_Mews,_Paddington.jpg)                                                                         | Oxfordian Kissuth  | CC BY-SA 3.0  | CC BY-SA 4.0    |
| `rome.svg`       | Via della Scala, Trastevere          | [Via della Scala Trastevere.jpg](https://commons.wikimedia.org/wiki/File:Via_della_Scala_Trastevere.jpg)                                                                         | Jensens            | Public domain | CC0 1.0         |
| `istanbul.svg`   | Wooden and stone houses in Balat     | [Balat houses.jpg](https://commons.wikimedia.org/wiki/File:Balat_houses.jpg)                                                                                                     | Antoloji           | CC BY-SA 4.0  | CC BY-SA 4.0    |
| `new-york.svg`   | Lower Bushwick Avenue, Brooklyn      | [Lower bushwick ave.jpg](https://commons.wikimedia.org/wiki/File:Lower_bushwick_ave.jpg)                                                                                         | Noremacmada        | Public domain | CC0 1.0         |
| `tokyo.svg`      | A back lane in Kagurazaka            | [Evening view - Kagurazaka, Tokyo - DSC04447.jpg](https://commons.wikimedia.org/wiki/File:Evening_view_-_Kagurazaka,_Tokyo_-_DSC04447.jpg)                                       | Daderot            | CC0           | CC0 1.0         |
| `sydney.svg`     | McElhone Street, Woolloomooloo       | [McElhone Street, Woolloomooloo, New South Wales (25292359593).jpg](<https://commons.wikimedia.org/wiki/File:McElhone_Street,_Woolloomooloo,_New_South_Wales_(25292359593).jpg>) | Jeremy from Sydney | CC BY 2.0     | CC BY-SA 4.0    |
