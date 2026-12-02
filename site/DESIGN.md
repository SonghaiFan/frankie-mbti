# MBTI: the story behind a collection of perspectives

This version follows the latest user direction: one immersive genuine App visual at the opening, then a distinct editorial introduction to the knowledge and technology behind it. It supersedes the earlier interactive type-atlas draft.

## Editorial thesis

A four-letter code is an entry point. The interesting structure is a statement’s relationship to its subject, context and source. The actual Claim graph gives this page a story the already self-explanatory App does not need to repeat.

The page tells that story through four connected ideas:

1. Begin with an observation: a real Claim record, c004-01, keeps its subject, context and source.
2. Give connections a place: explain a graph database using the actual Neo4j relations, with a small static relationship figure.
3. Follow a path and keep its scope: show how direct type claims differ from claims reached through group membership.
4. Explain the two data layers: core profiles are bundled; a Next.js server service can read Neo4j perspectives and fall back to local seeds.

`RESEARCH.md` was written before this implementation. It records owning source paths and official Neo4j citations, confirmed behavior, interpretation and unknowns. No personal founder story or undocumented technology-selection motive is invented.

## Visual direction

Reading this as an editorial introduction for curious readers, with the App’s quiet white-and-green identity. Native CSS; DESIGN_VARIANCE 5, MOTION_INTENSITY 2, VISUAL_DENSITY 2.

- The opening gives the real type stage a large, uninterrupted frame. There is one primary App action.
- The article uses a narrower measure, generous paragraph leading and substantial chapter spacing, creating a deliberate move from seeing the App to understanding the collection.
- The graph figure grows naturally from a concrete record. Typed arrows organise real meaning; they are not decorative graph wallpaper or a graph editor.
- A short Cypher pattern and a plain request path explain the actual implementation without building another product interface.
- Sources sit near the claims they support. Further reading closes the article.
- Light/dark semantic tokens preserve reading contrast. Mobile has explicit type sizes, diagram stacking and code overflow contained within its block. Reduced motion disables link movement and smooth scrolling.

## Intentionally removed

No preference workbench, function-selector toy, character index, screenshot tabs, GIF or demo chapters appear in the final main content. The browser does not load profile JSON, an App framework, a Neo4j client or model code. `landing.js` is retained as a historical marker only and is not loaded; the article and navigation use native HTML and CSS.

The older `demo.js`, `recording.js` and unused original media remain historical source assets; the final document does not load them. App interaction stays at the existing App destination.

## Intellectual and implementation boundaries

The page distinguishes collection provenance from verification. Source nodes currently contain a catalogue number and title, not verified original-publication links. Function relationship annotations describe how the collection connects material; they do not establish measured psychological truth.

The Cypher pattern is excerpted from the actual claim reader. The relationship figure uses c004-01’s metadata. Server-side loading, client requests, local fallback and the locally bundled core are described from their owning source files. No database connection, migration, environment inspection or model call was performed.

Routes, canonical/alternate/OG metadata, approved signature/icons and App destination remain. Existing `#framework`, `#demo`, `#screens`, `#use` and `#start` deep links resolve to relevant static sections.

## Verification

Build, syntax, local resources, unique IDs and one-h1 checks are run against both languages. Browser review covers 1440px, 390px, 320px and Chinese dark/reduced-motion. The main-content acceptance condition is exactly one genuine App image and zero UI demo controls. Structured results and captures live in the coordinator’s 2026-12-02 visual-review directory.

Lighthouse is not installed; no score or timing benchmark is claimed.
