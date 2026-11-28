# Street drawings

`streets.py` draws the 8 street drawings in `public/assets/streets/` that sit behind the Arrival fact card (Story 2.3, issue #106). Claude (Anthropic) wrote it in an AI-assisted session on 2026-11-28, on Christian's instruction, in the style of the Paris street in mockup F2. The drawings are not based on photos.

- Small helpers at the top draw house fronts, windows, doors, bikes, lamps and the pavement. One function per destination draws its street, and `CITIES` maps each destination id to its function.
- The ground line is at y = 250, so the street shows above the sheet, with empty sky above it.

Run it from this folder to redraw all 8 files, then run `npm test`:

```sh
cd tools/street-drawings
python3 streets.py
```

Without an argument it writes to `../../public/assets/streets/`; pass a directory to write somewhere else. The script uses only the Python 3 standard library. The output follows the content rules (NFR-7) that `tests/content/content.test.ts` checks: `viewBox="0 0 375 520"`, the theme `<style>` block first, strokes in `currentColor` inside one `<g fill="none" stroke="currentColor">`, no fills, and no text, scripts or external references. `ArrivalSheet` uses each file as a CSS mask, so any filled area would show as solid ink.

The drawings are released under CC0 1.0 (AI-generated; any rights waived by the Worldbound team). See `public/assets/streets/README.md` for the NFR-8 review.
