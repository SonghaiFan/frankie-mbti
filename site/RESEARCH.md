# Frankie MBTI: a graph of perspectives

Research completed 2026-12-02, before the editorial redesign. Read-only source inspection and primary documentation only. No database connection, graph command, migration, environment-file read or model call was made.

## Distinct role for this page

The Web App already explains its switches and profiles by being used. A separate Pages introduction earns its place by explaining the underlying question: how can a collection keep a statement attached to its subject, context and source, instead of treating a type label as a complete description of a person?

That is an editorial interpretation of the implemented data model, not a documented founder-origin story. The page should open with one genuine App visual and one App action, then offer a readable, source-backed account of the claim graph and its limits. It should not reproduce preference controls, a character index, screenshot tabs or a recording chapter.

## Claim-level evidence

| Claim | Owning primary source | Status / precise boundary |
| --- | --- | --- |
| Core profiles, groups, functions and pair readings are local app data and do not require a database. | [README, Before you start](https://github.com/SonghaiFan/frankie-mbti/blob/main/README.md), [project guide, data layers](https://github.com/SonghaiFan/frankie-mbti/blob/main/docs/guide.md), `src/data/core/mbti-data.ts` | Confirmed. Do not market every screen as a live graph query. |
| The claim schema has a statement, kind, subject(s), sourceIndex and optional context, function, trait, advice and boundary fields. | [ClaimRecord](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/data/claims/index.ts) | Confirmed in the TypeScript interface and bundled JSON. |
| The migration defines Claim→Source `FROM_SOURCE`, Claim→Type/Group `ABOUT`, Claim→Context `IN_CONTEXT`, Claim→Function `GROUNDED_IN`, Claim→Trait `SHOWS_TRAIT`; function relationships carry an `evidence` property. | [claim migration](https://github.com/SonghaiFan/frankie-mbti/blob/main/scripts/graph/migrate.mts#L394) | Confirmed by inspected Cypher source; the migration was not executed. This is the model the script constructs, not proof of live database contents. |
| Source nodes store an index and title. They are not a bibliography of externally verified studies or a guarantee of original-source retrievability. | [sources.json](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/data/claims/sources.json), [Source rows in migration](https://github.com/SonghaiFan/frankie-mbti/blob/main/scripts/graph/migrate.mts#L394), [guide](https://github.com/SonghaiFan/frankie-mbti/blob/main/docs/guide.md) | Confirmed fields. Original authorship and external original URLs are unknown from these records. |
| A concrete record, `c004-01`, has subject Group:FJ, sourceIndex:4, contexts 社交 and 友情, and Function:Fe with evidence `contextual`. | [batch-001.json](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/data/claims/batch-001.json#L289), [source title list](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/data/claims/sources.json) | Confirmed. Its statement is a perspective from this collection, not an empirical claim endorsed by the landing page. The static diagram uses this record’s metadata. |
| Type:INFJ belongs to Group:FJ through the core groups data’s typesWith letter matcher. | [group data](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/data/core/mbti-data.ts#L833) | Confirmed. This permits a group-level statement to appear while reading INFJ; it does not make the statement individually true. |
| Claims are loaded both directly about a type and indirectly through its groups. Direct claims rank first; among group claims, smaller groups are more specific. | [loadFromGraph Cypher](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/services/claims-service.ts#L81), [loadLocal](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/services/claims-service.ts#L149) | Confirmed query and equivalent fallback logic. |
| For each type the service loads the claim set and facets; context/kind/keyword/function filtering and pagination then occur in the service’s JavaScript. | [getClaimsForType](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/services/claims-service.ts#L224) | Confirmed. Do not say every UI filter executes a new graph traversal. |
| The browser calls a Next.js route, and the route calls the claim service. Neo4j’s JavaScript driver is used on the server. | [browser hook](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/hooks/use-type-claims.ts), [route](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/app/api/mbti/claims/route.ts), [driver wrapper](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/lib/neo4j.ts) | Confirmed source boundary; no credential values inspected. |
| Missing driver configuration, a caught session failure or an empty graph result leads to the bundled local claim layer. Responses identify `neo4j` or `local_fallback`; the type-level result is cached for ten minutes. | [Neo4j wrapper](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/lib/neo4j.ts#L5), [loadType](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/services/claims-service.ts#L189) | Confirmed behavior in source. Current live backend health was not tested. |
| The migration validates source IDs, subjects, function/context vocabularies and other structural consistency before connecting; `--dry-run` returns before driver creation. | [validation](https://github.com/SonghaiFan/frankie-mbti/blob/main/scripts/graph/migrate.mts#L125), [main](https://github.com/SonghaiFan/frankie-mbti/blob/main/scripts/graph/migrate.mts#L545) | Confirmed by reading. Even the dry-run command was not needed or executed. Structural validation does not establish psychological validity. |
| Neo4j’s property graph represents entities as nodes, typed/directed relationships between nodes, and properties on nodes/relationships. | [Neo4j graph concepts](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/) | Confirmed official documentation, consulted 2026-12-02. Use this only to explain the implemented claim model. |
| Cypher can express graph patterns and retrieve matching paths through `MATCH`. | [Cypher patterns](https://neo4j.com/docs/cypher-manual/current/patterns/) | Confirmed official documentation. The page’s tiny code example is a real excerpt from this app’s query, not a runnable console. |
| Neo4j driver documentation recommends passing query parameters separately rather than concatenating values. The app passes `{ code }` separately to `session.run`. | [Neo4j JavaScript query parameters](https://neo4j.com/docs/javascript-manual/current/query-simple/#query-parameters), [app query](https://github.com/SonghaiFan/frankie-mbti/blob/main/src/services/claims-service.ts#L83) | Confirmed; no claim of using the docs’ newer `Driver.executeQuery` method. |

## Confirmed / interpretation / unknown

**Confirmed:** The distinction between core and claim data; the relation names; the concrete c004-01 example; direct/group query paths; local fallback; server/browser separation; source number/title and optional scope/context metadata.

**Interpretation suitable for editorial prose:** Graphs make it natural to keep a statement connected to multiple contexts and sources. That relational structure gives readers questions to ask about a description. This follows the model but is not evidence of a recorded personal motivation for choosing Neo4j.

**Unknown:** Why the original author selected Neo4j over alternatives, the current AuraDB’s availability or exact loaded records, original-source URLs/authors beyond the title registry, any measured accuracy of type observations, performance superiority over a relational database. None is claimed.

## Planned editorial argument

1. One immersive real type-stage capture introduces a familiar four-letter starting point.
2. A description has a source and a situation: explain the atom of the collection, a Claim.
3. Introduce Neo4j through the actual c004-01 relationships, using a small static diagram. Explain what nodes and edges retain.
4. Follow the real INFJ → FJ ← Claim query path; explain why inherited group content retains its scope rather than becoming an individual verdict.
5. Explain the two data layers and server fallback in a short readable closing section. Close on reflection, keeping claims as perspectives.

Citations sit next to the public page’s technical/model claims. Primary Neo4j material is paraphrased concisely; source text is not reproduced at length.
