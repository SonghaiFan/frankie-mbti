# MBTI editorial introduction maintenance

The introduction is a static, bilingual companion to the App. Its job is to explain the collection’s claim graph and the ideas behind it. The App itself owns exploration and controls.

- Introduction: https://songhaifan.github.io/frankie-mbti/
- App: https://frank-mbti.vercel.app
- Source-backed editorial research: `site/RESEARCH.md`
- Current design rationale: `site/DESIGN.md`

## Current sources and build

`site/landing.py` owns both article translations, citations, the one-image opening and the static relationship figure. `site/landing.css` owns the reading layout and dark/mobile tokens. `site/landing.js` is a retained marker and is not loaded by the article; the final page needs no JavaScript.

`site/build.py` remains the publishing entry point. Its original content/asset assembly runs before the editorial renderer, preserving metadata and approved branding. The final renderer replaces the App-like body and removes the old profile JSON and demo script. Only the final editorial body is visible.

```sh
python3 site/build.py --out _site
node --check site/landing.js
python3 -m http.server 8356 --bind 127.0.0.1 --directory _site
```

The existing Pages workflow publishes `_site/`. No App build, database connection, environment file or AI call is needed.

## Research refresh

When the graph implementation changes, inspect these owning files before updating either translation:

| Subject | Owning source |
| --- | --- |
| Core/local versus claim data | `README.md`, `docs/guide.md`, `src/data/core/mbti-data.ts` |
| Claim schema and bundled fallback index | `src/data/claims/index.ts` |
| Real example c004-01 | `src/data/claims/batch-001.json` |
| Source catalogue fields | `src/data/claims/sources.json` |
| Relations and migration validation | `scripts/graph/migrate.mts` (read only for this workflow) |
| Direct/group query and filtering | `src/services/claims-service.ts` |
| Route and browser boundary | `src/app/api/mbti/claims/route.ts`, `src/hooks/use-type-claims.ts` |
| Driver failure/configuration behavior | `src/lib/neo4j.ts` |

Use official Neo4j graph/Cypher documentation for general database concepts. Keep citations near technical claims. Update `RESEARCH.md` to distinguish confirmed behavior from editorial interpretation and unknowns. Do not infer the author’s private motivation, current production database health or psychological validity from the existence of graph data.

The current figure selects real relations from c004-01. It omits the second context and trait links explicitly; do not add a plausible-looking edge that is absent from the record. `GROUNDED_IN.evidence` is collection metadata, not a scientific confidence score.

## Image and retained original media

The only App visual in the final main content is `site/assets/types-current.png`: home/default INFP after the character and four switches settled. Source UI: `src/components/type-stage.tsx`, `src/components/morph-figure.tsx`. Keep the full real capture; the opening crops it responsively.

Original captures remain available for provenance but are not rendered below the hero:

| Retained asset | Original capture flow |
| --- | --- |
| `profile-current.png` | ENFP expanded profile / four-dimension section |
| `groups-current.png` | Four families and sixteen characters loaded |
| `claims-current.png` | Actual perspective records and source labels settled |
| `pairing-current.png` | Two type reels and interpretation settled |
| `demo.gif` | Actual INFP → ENFP → ESFP preference switches, sampled and retimed |

Do not trigger AI Send, connection tests or database actions to refresh images. The approved banner and `docs/readme/assets/frankie.svg` signature retain their existing ownership and provenance.

## Acceptance

Check EN and 中文 at 1440px, 390px and 320px; Chinese dark/reduced-motion; one h1, one genuine App image in `main`, zero duplicated product controls, all citations and local assets, header/App links and `#framework`, `#demo`, `#screens`, `#use`, `#start`. The static relation figure and query block must fit their containers without document overflow.

Commit/push/deploy only when separately authorised for publication. This redesign has not been committed, pushed or deployed.
