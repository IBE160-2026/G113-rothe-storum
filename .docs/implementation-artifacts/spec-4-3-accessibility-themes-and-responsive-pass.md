---
title: 'Story 4.3 — Accessibility, themes and responsive pass'
type: 'quality'
created: '2026-11-28'
status: 'done'
baseline_commit: '262aab1'
route: 'direct'
context:
  - '{project-root}/.docs/implementation-artifacts/epic-4-context.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/DESIGN.md'
  - '{project-root}/.docs/planning-artifacts/ux-designs/ux-worldbound-nomad-2026-10-13/EXPERIENCE.md'
---

## Intent

Check every screen and sheet for NFR-4 / NFR-5 (targets, contrast, not colour alone, 200 % text, keyboard, back model, reduced motion) at 375 px, tablet and PC in both themes, fix what fails in Thomas's UI, and write the short report. Owner: Thomas (#11, #76).

## Delivery

The pass touches several open branches, so it is split:
- **#96** (from `main`): unavailable primary style.
- **#98** (from `main`, part 1, closes #97): rem type sizes; strip, day chip and wordmark at 200 %.
- **This PR** (from `main`, part 2): icon buttons keep 44 px; `contrast.spec.ts`; `touch-targets.spec.ts`; the report `.docs/test-report/accessibility-report.md`.
- **#91** (Story 2.4): the popstate fix and 4:3 sight drawings, found during 4.2/4.3.
- **#105** (this story, part 3): `document.title` per screen (`useDocumentTitle`).
- **#95** (Story 4.2): `accessibility.spec.ts` (keyboard only, Back/Esc, reduced motion, dark mode).

## Acceptance Criteria

See the report: AC 1 and 2 are met for every screen that exists; AC 3 is the report.

- **`document.title` per screen (#105):** done for Start, Intro, Map, City day, Day complete, the Journey summary ("Journey summary — Worldbound", Story 3.3, `JourneySummary`) and the error screen ("Travel interrupted — Worldbound"). Sheets keep the title of the screen under them. Tested through the real app in `DocumentTitle.test.tsx` and in `ErrorBoundary.test.tsx`.
- **Check for whoever merges a new full screen:** it calls `useDocumentTitle(copy.titles.…)`, and `DocumentTitle.test.tsx` gets a line for it. Still to come: the Passport (Story 2.5, #124). Story 3.2 (#114) adds sheets only, and sheets get no title.

## Verification (2026-11-28, Chrome, macOS 13.7.8)

- `npm run lint`: exit 0; `npm test`: 474/474; `npm run build`: ok
- e2e on this branch: see the PR (the new specs plus the existing ones)
- Scratch audits over all open branches merged together: contrast (0 failures, light and dark), focus visible (0), names (all named), targets and widths (the failures in the report, then 0)

## AI Involvement

Audits, fixes and the report by Claude Code (Opus 5.5) on Thomas's instruction. No human test results are claimed by Claude. The VoiceOver pass was run by Christian on an iPhone (`voiceover-uj1-2026-12-12.md`, `voiceover-work-2026-12-12.md` and `voiceover-passport-2026-12-13.md`); with the Passport run on 2026-12-13 the story is done.
