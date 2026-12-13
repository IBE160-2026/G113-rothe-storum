# Accessibility, themes and responsive pass (Story 4.3)

**Date:** 2026-11-28. **Checked by:** Claude Code (Opus 5.5), for Thomas Rothe, with scripts in Google Chrome on macOS 13.7.8. **Not** a manual test by a person, and no screen reader was used. A short manual pass with VoiceOver is still open (see Limits).

**Scope:** every screen and sheet that exists at the time: Start, Intro, Map, menu, route sheet, Travel home, the temporary end screen (`main`), the arrival card and city-day card (#83), City day, Day complete and the Polaroid sheet (#91). Checked on a scratch merge of all open branches (`main` + #83 + #91 + #95 + #96 + #98), not pushed. Not covered: Passport/album (Story 2.5) and the Call home and Can't-continue sheets (3.2), which do not exist yet. The Journey summary (3.3, #101) was checked later on a scratch merge; see Open.

## Acceptance criteria (epics.md, Story 4.3)

| AC | Result | Evidence |
|---|---|---|
| 1 Every screen at 375 px, tablet and PC, light and dark: targets ≥ 44 px, text contrast per DESIGN.md, not colour alone, layout works at 200 % text | ✅ after the fixes below, for the screens that exist | Tables below; e2e `contrast.spec.ts`, `touch-targets.spec.ts`, `text-200.spec.ts` (#98) |
| 2 Keyboard only: a full journey, sheets trap and return focus, Esc/back follow the back model | ✅ for the journey up to Day complete and travel home | e2e `accessibility.spec.ts` (#95); unit tests of `wrapTab` per sheet; Back/Esc in `arrival.spec.ts`, `city-day.spec.ts`, `travel.spec.ts` |
| 3 A short test report: what was checked, what failed, what was fixed | ✅ this file | — |

## What was checked

| Check | How | Result |
|---|---|---|
| Text contrast | Every visible text element: computed colour against its opaque background, WCAG ratio, 4.5:1 (3:1 for large text), light and dark, 13 screen states incl. unavailable rows, the low-money city day and the reasons in Rome (UJ-2) | **0 failures.** A control (#bbb on white, 1.92:1) is caught. Placeholder: 6.8:1 light, about 7:1 dark |
| Non-text contrast | DESIGN → Contrast targets (measured pairs) for focus ring, slot dashes, unavailable fill | As DESIGN lists; the light `slot-dash` (2.0 / 1.6:1) is decorative and never the only cue |
| Targets ≥ 44 × 44 | Every visible button, link and option row, 320 / 375 / 768 / 1280 px, 100 % and 200 % text | **Failed:** close buttons and the menu button shrank to 28–42 px → fixed |
| 200 % text | Root font size 200 %; horizontal scroll, text cut off, text overflowing its box | **Failed:** text did not scale at all (px) → fixed (#97); then the strip, the day chip and the wordmark at 320 px → fixed. Sheets scroll inside (route sheet, City day footer) |
| Widths | 320, 375, 768 and 1280 px, every screen | No horizontal scroll after the fixes |
| Focus visible | Tab through every screen and sheet; every focused element has an outline or ring (radios: their row) | 0 problems |
| Names | One `h1` per screen, every control and dialog named, every `<img>` with `alt`, `document.title` | All named. **Gap:** the title changes only on Day complete (EXPERIENCE → Focus on change wants every screen) — open |
| Keyboard only | Start → route sheet (radio arrows) → arrival → City day (Space toggles) → Day complete → polaroid (Esc) → Map | Works; focus on each new headline, back on the opener |
| Announcements | The running total's polite live region; Day complete's headline announces the stamp | Present (e2e checks the live region text) |
| Reduced motion | The only animation is the stamp landing | Off with `prefers-reduced-motion` (e2e) |
| Not colour alone | Code and screens | Unavailable: block icon + reason + dashed border; warnings: glyph + "Heads up"; goal line: icon + border style + words; stamped slots: check mark; map markers: shape; toggles: "Add"/"Added" + `aria-pressed` |
| Disabled states | `aria-disabled` controls | **Failed:** an unavailable primary looked active → fixed (#96, DESIGN button-unavailable) |

## What failed and what was fixed

| # | Finding | Fix | PR | Regression test |
|---|---|---|---|---|
| 1 | Unavailable primary button looked like an active one | `button-unavailable` style | #96 | `unavailable.spec.ts` |
| 2 | Type sizes in px: text ignored the reader's text size | Font tokens in rem (logo, stamp code, slot numeral stay px) | #98 (#97) | `text-200.spec.ts` |
| 3 | 200 %: passport strip pushed its slots off screen | Strip wraps | #98 | `text-200.spec.ts` |
| 4 | 200 %: the day chip hid "30" under the money chip | Value may wrap | #98 | `text-200.spec.ts` |
| 5 | 320 px + 200 %: the wordmark made the Map scroll sideways | Wordmark kept in px (it is the logo) | #98 | `text-200.spec.ts` |
| 6 | Close and menu buttons shrank to 28–42 px | `flex: none` on icon buttons | this PR | `touch-targets.spec.ts` |
| 7 | Closing a polaroid on Day complete went to the Map (keyboard test) | One owner per popstate | #91 | `CityDayApp.test.tsx`, `accessibility.spec.ts` |
| 8 | Sight drawings cropped to squares | 4:3, `contain` | #91 (#46) | — (checked on a scratch page, 16 drawings, both themes) |

## Open

- **`document.title`** per screen (EXPERIENCE → Focus on change): only Day complete sets it. To do in `App` after #83 and #91 are merged, to avoid conflicts.
- **The arrival card, City day and Day complete in the committed contrast/target tests:** the scratch run found no failures; they are added to `contrast.spec.ts` and `touch-targets.spec.ts` when #83 and #91 are on `main`.
- **Polaroid at 200 % text:** in the Journey summary of #101 (Story 3.3, checked on a scratch merge with #98), the 118 px wide print breaks words in the middle ("Nyhav n can…", "COPENH AGEN"). Nothing is lost (the full name is in the accessible name and the Polaroid sheet), but it reads badly. `Polaroid` is Christian's component; noted for him in the review of #101.
- **Journey summary (#101):** checked on the same scratch merge, both outcomes "Almost there." and "The adventure ends here.", light and dark, 320 / 375 / 768 / 1280 px, 100 % and 200 %: text contrast 0 failures, no target under 44 px, no horizontal scroll, no overflowing text.
- **Screens that do not exist yet** (2.5, 3.2): checked when they are built.

## VoiceOver pass (to be done by a person, Story 4.3)

**Done 2026-12-12** by Christian on an iPhone (iOS 27.2.1, Safari, Pages `4d4f494`), not on a Mac: `voiceover-uj1-2026-12-12.md`. Everything else as expected, with these exceptions: the Day complete stamp sentence was read twice (fixed, `1487c3a`); the Passport screen itself (step 6, second half) was not opened that day, and was tested separately on 2026-12-13, all as expected (`voiceover-passport-2026-12-13.md`); the escape gesture on a sheet left the game to the Start screen with "Continue journey" (#151). Planned for Thomas in the final week (#140); run by Christian instead. The table below is the original plan.

**Setup:** an iPhone (Settings → Accessibility → VoiceOver; triple-click the side button if the shortcut is on) with Safari, or a Mac with VoiceOver (Cmd+F5) and Safari, on `npm run preview -- --host` from `main`. Swipe right to move, double-tap to activate (on the Mac: VO+arrows, VO+Space).

| # | Step (UJ-1 path and the end sheets) | What should be heard | Heard? | Note |
|---|---|---|---|---|
| 1 | Start: name field, New journey | the heading, "Your name", the button | | |
| 2 | Map: status bar and passport strip | "Day 1 of 30", the money, "Explorer passport, 0 of 5 stamps" | | |
| 3 | A destination chip, then the route sheet | the city, each mode with price and days, a reason on an unavailable row | | |
| 4 | Travel, then the arrival card | "Welcome to …", the fact, "Plan the day", "Just passing through" | | |
| 5 | City day: two sights, End the day | each sight with price and state, the total on the button | | |
| 6 | Day complete, then the passport | "…, stamped.", the stamp count; the Stamps and Album tabs | | |
| 7 | Close a sheet with the escape gesture (two-finger scrub) | focus back where it was | | |
| 8 | Call home (Rome with €20, UJ-2) and Can't-continue | the offer, its cost, "Not now"; the stranded or out-of-days headline | | |
| 9 | Journey summary | the headline, stamps, days, money, "New journey" | | |

Anything that is not heard, read twice, or in the wrong order is a finding: note it here and, if it blocks a player, open an issue after both approve.

## Limits

- Chrome only. Playwright has no Firefox or WebKit for macOS 13; iOS Safari and Android were not tested.
- 200 % text is simulated with a 200 % root font size, not the browser's text-size setting.
- The audits above used no screen reader. The VoiceOver pass was done later by Christian on an iPhone with Safari (UJ-1 on 2026-12-12, the Passport on 2026-12-13, see VoiceOver pass); not on a Mac.
- **Work screens (2026-12-12):** VoiceOver checked by Christian on an iPhone, all points passed (`voiceover-work-2026-12-12.md`, #166). axe found `label-content-name-mismatch` (WCAG 2.5.3) on the answer buttons and the passport strip; a known limitation for voice control (#190). The UJ-1 pass was done later the same day (see VoiceOver pass).
- This is not a full WCAG 2.2 audit; it covers the checks in Story 4.3 and epic-4-context.
