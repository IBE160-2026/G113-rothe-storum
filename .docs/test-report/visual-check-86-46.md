# Visual check: Polaroid, Stamp and the sight drawings (#86, #46)

**Date:** 2026-11-30. **Checked by:** Claude Code (Opus 5.5), for Christian Storum, with a temporary Playwright script in headed Google Chrome 158 (`PW_CHANNEL=chrome --headed`, Playwright 1.65.1) on macOS 27.2. The script was deleted after the run and is not committed. The screenshots were also looked at by the same agent. **Not** a manual check by a person.

**Build:** `main` at `e71aff1`, built and served as the e2e tests do (`npm run build && npm run preview`, port 4173). Viewport 375 × 812, touch, device scale 1 (the stamp close-ups at scale 3).

**Light and dark:** set with Playwright's `emulateMedia({ colorScheme })`. That is the same `prefers-color-scheme` media query and the same rendering in Chrome as a macOS system setting, but it is emulated, not a change of the system setting.

**Journey:** the UJ-1 script (Ingrid) from `tests/e2e/journeys.spec.ts`: Copenhagen, Paris with Eiffel Tower and Louvre, London, Rome, Istanbul, then home by plane. That shows the drawings on City day, Day complete, the Journey summary and the Polaroid sheet.

## #86: Polaroid and Stamp

| Check | Result | Evidence |
|---|---|---|
| Polaroid `summary` is 118 px wide, as computed in `Polaroid.module.css` | ✅ `offsetWidth` 118 px in both themes (CSS width 104 px + 2 × 6 px padding + 2 × 1 px border, content-box) | `measurements.json` → `*:summary-print` |
| Same width as the J1 mockup | ✅ `.albumstrip .polaroid` in `mockups/screens-core.html` measures 118 px too (border-box, 5 px padding) | `measurements.json` → `mockup:albumstrip-polaroid` |
| Photo area | ⚠️ different from the mockup, by design. The app's photo is 104 × 78 px (4:3, EXPERIENCE → Content Assets). The mockup's is 106 × 62 px (about 1.7:1). So the print is taller than in J1 (171 px). The 4:3 rule wins over the mockup, so this is not a bug. | `summary-light.png`, `measurements.json` |
| Stamp in light and dark | ✅ ring, dashed inner ring, code and check in the theme's stamp colours; the check is visible in dark too, so the state is not colour alone (DESIGN → Stamp → Dark) | `summary-stamps-closeup-*.png`, `stamps-zoom-app-*.png` |
| Stamp against the mockup | ✅ same geometry as the `st-cph` symbol (code at y 22, check `M18 27l5 5 9-9`); at 3 × scale the app and the mockup look the same. The right arm of the check comes close to the last letter of the code in both. | `stamps-zoom-app-light.png` vs. `stamps-zoom-mockup.png` |
| Day complete landing stamp (96 px) | ✅ once the 600 ms `land` animation has run. The first screenshot, taken during the animation, showed it faded; that is the animation, not the end state. | `daycomplete-paris-*.png` |
| StampSlot | ✅ in the strip on City day and Day complete (numbered dashed circles, the filled ones with a check), light and dark. | `cityday-paris-selected-dark.png`, `daycomplete-paris-*.png` |

The stamp close-ups at 3 × scale (`stamps-zoom-app-*.png`) are the Stamp markup and CSS tokens copied into a test page, not the React component itself. The 1 × screenshots of the summary are the component.

Not covered: the 80 px stamps and 72 px slots on the Passport, and `stampAngle`. Neither is on `main` yet (#124, #123).

## #46: The sight drawings in a real browser

| Check | Result | Evidence |
|---|---|---|
| All 16 drawings load and follow the theme | ✅ all 16 loaded (`naturalWidth` 800 × 600) through `<img>`. Strokes are dark ink on paper in light mode and light ink on navy in dark mode, and are readable in both. | `all-16-sights-light.png`, `all-16-sights-dark.png` |
| 4:3 at every display size | ✅ within rounding to whole pixels: City day card 109 × 82 (1.329), Day complete 115 × 86 (1.337), summary 104 × 78 (1.333), Polaroid sheet 317 × 238 (1.332). | `measurements.json` |
| Loaded through `<img>` or CSS, never inlined | ✅ every sight image is an `<img src=".../assets/sights/*.svg">`; no inline `<svg>` with a `<style>` block on City day or the summary. | `measurements.json` → `*:inlineSightSvg` = 0 |
| Strokes in the app, light and dark | ✅ City day, Day complete, summary and Polaroid sheet | `cityday-*.png`, `daycomplete-paris-*.png`, `summary-*.png`, `polaroid-sheet-*.png` |

The arrival card on `main` shows no sight drawing: it has the fact card and a plain paper layer where the street drawing goes (#112). The 16-drawing sheet is a test page on the app's own origin and theme colours, with the same `<img>` loading as the app; the six drawings for New York, Tokyo and Sydney are only seen there, not inside the app, because UJ-1 does not visit those cities.

## Findings

None that need a fix. One observation for the design: the summary polaroid is taller than in J1 because the photo is 4:3 (see the table above). If that should change, it is a question for Thomas, not a bug.

## Files

All in `screenshots/gh-86-46/`: `all-16-sights-{light,dark}.png`, `arrival-copenhagen-*.png`, `cityday-copenhagen-*.png`, `cityday-paris-selected-*.png`, `daycomplete-paris-*.png`, `summary-*.png`, `summary-stamps-closeup-*.png`, `polaroid-sheet-*.png`, `stamps-zoom-app-*.png`, `stamps-zoom-mockup.png` and `measurements.json` (the raw numbers).
