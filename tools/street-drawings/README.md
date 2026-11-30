# Street drawings

These scripts draw the 8 street drawings in `public/assets/streets/` that sit behind the Arrival fact card (Story 2.3, issue #106). Claude (Anthropic) wrote them in an AI-assisted session on 2026-11-29, on Christian's instruction, working from reference photos on Wikimedia Commons that Christian chose. They replace a first version from 2026-11-28 that was not based on photos and did not pass the NFR-8 review (see `public/assets/streets/README.md`).

- `streetlib.py` builds on the shared helpers in [`../sight-drawings/lib.py`](../sight-drawings/lib.py) (line weights, depth layers that hide what lies behind them, hatching, leafy trees). `Street()` maps the photo's pixels onto the 375 × 520 canvas: the photo fills the width at the top, so the street shows above the sheet. Strokes are half the sight drawings' weight. `OnePoint` places walls, windows and cars in one-point perspective, and `setts()` draws cobblestones.
- Each `<id>.py` draws one street. Its first comment line names the reference photo, the photographer, the licence and the Commons page. The same data is in `content/destinations.json` (`streetSource`, `streetAuthor`, `streetLicence`) and the README credits table. People, lettering, number plates and flags in the photos are left out.

Run a script from this folder to redraw one file, then run `npm test`:

```sh
cd tools/street-drawings
python3 copenhagen.py
```

The scripts use only the Python 3 standard library. The output follows the content rules (NFR-7) that `tests/content/content.test.ts` checks: `viewBox="0 0 375 520"`, the theme `<style>` block first, strokes in `currentColor` inside `<g fill="none" stroke="currentColor">` groups, no text, scripts or external references, and fills only inside the `<mask>` elements that hide the lines behind a nearer layer. `ArrivalSheet` uses each file as a CSS mask, so only the strokes show.

The masks are flat (`flat_svg()` in `streetlib.py`, #112): each layer's strokes get one mask with the occluders of every layer drawn after it. Each occluder is defined once in `<defs>` (`<path id="o…">`, black only) and used with `<use href="#o…">` inside the masks. The sight drawings' `lib.D.svg()` nests the masks instead, one level per layer. For the streets, nested up to 83 levels deep (Istanbul), the nesting made WebKit without a GPU (CI) take 5–14 s to draw an Arrival card, and UJ-1 timed out; with flat masks the picture is the same (pixel comparison, 2026-11-30: at most 0.6 % of pixels differ, only in edge anti-aliasing).

A drawing made after a CC BY or CC BY-SA photo is a derivative work and is licensed CC BY-SA 4.0. A drawing made after a public-domain or CC0 photo is CC0 1.0. See "Content and image credits" in the main README.
