# Landing asset inventory

Audited 2026-12-02 before redesign. Existing real screenshots were inspected visually. Original capture dates and states remain in `GUIDE.md`.

## Design read

Light character-led editorial exploration. Native CSS keeps the existing standalone build. DESIGN_VARIANCE 7, MOTION_INTENSITY 3, VISUAL_DENSITY 3.

Visual hammer: Original type characters and four preference switches.

Source of truth: `src/components/type-stage.tsx; src/data/core/mbti-data.ts`. Existing icons, approved Frankie signature and lockups retained. No invented metrics, testimonials or UI.

## Collected captures

| Source | Dimensions | Provenance |
| --- | --- | --- |
| `site/assets/claims-current.png` | 1468 × 1247 | Actual app capture; see GUIDE.md for capture state. |
| `site/assets/groups-current.png` | 1468 × 1247 | Actual app capture; see GUIDE.md for capture state. |
| `site/assets/pairing-current.png` | 1468 × 1247 | Actual app capture; see GUIDE.md for capture state. |
| `site/assets/profile-current.png` | 1468 × 1247 | Actual app capture; see GUIDE.md for capture state. |
| `site/assets/types-current.png` | 1468 × 1247 | Actual app capture; see GUIDE.md for capture state. |

## Demonstration

A short safe real-browser interaction recording will be collected. No model call or device access is required.

## Composition

One hero claim, one app CTA, large real product visual, four visual value chapters. Preserve functional explainer demo. Technical and operational notes move into a disclosure below the value chapters.

## New recording, 2026-12-02

`site/assets/demo.gif`: 18 actual browser screenshots at 1440×1000, encoded at 3 fps to 900px wide. Real INFP → ENFP → ESFP preference-switch interactions. Compressed and retimed demonstration, not a performance measurement. No AI action or private data. Recorded from the configured public app destination.

## Brand asset sources

- `public/frankie-mbti-app-icon.svg`
- `public/frankie-mbti-lockup-dark.svg`
- `public/frankie-mbti-lockup.svg`
- `public/frankie-mbti-symbol-white.svg`
- `public/frankie-mbti-symbol.svg`
- Approved family signature: `docs/readme/assets/frankie.svg`.
- Character source: `public/mbti_img/*.svg`, current sixteen records extracted from `src/data/core/mbti-data.ts`.

## Verified locally

- Standalone Python build and JavaScript syntax checks pass.
- Four visual value chapters in both languages; original functional explainer preserved.
- Desktop (1440px), mobile (390px), and Chinese dark/reduced-motion mobile reviewed in browser: no horizontal document overflow.
- Demo control changes the real source-backed state; GIF loads only after explicit Play and is removed on Stop.
- Both languages have no missing local image/script/stylesheet paths or duplicate IDs.
- No app behavior, credentials, paid API calls, commit, push or deployment changes.

## Dedicated MBTI-only composition

The 2026-12-02 dedicated design uses the actual `types-current.png` as a rectangular specimen-board hero, retaining its INFP caption, beside source-profile navigation from `Mediator.svg`, `Campaigner.svg`, `Architect.svg` and `Entrepreneur.svg`. All sixteen original character SVGs appear in the source-data atlas. The three real context captures are `profile-current.png`, `groups-current.png` and `claims-current.png`. No new synthetic imagery or model output was introduced. `landing.js` owns the revised source-backed workbench and on-demand genuine GIF controls. See `DESIGN.md` for rationale and current verification.

## Latest editorial direction supersedes prior compositions

The knowledge/story redesign uses exactly one App visual, `types-current.png`, in the opening. Original SVGs, other screenshots and the genuine GIF remain retained source assets but are not used as index, controls, tabs or demo chapters below it. The one new explanatory figure is static HTML/CSS of actual c004-01 relationships; its source verification is in `RESEARCH.md`. Current purpose and acceptance supersede earlier “Composition” and interactive-atlas verification notes above.
