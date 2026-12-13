# K4 coverage log 2: additional modules

Target: /Users/blackened-blue/Desktop/codespaces/knowledge/15_Additional_Modules_Design.md
Code: teamai-cli at commit 56fabd9e8e7493efc140133ed095131e6ef26f8f (read-only; no runs, no writes to the repository).

## Sections written

Summary table, then seven module sections:

1. Recall (`teamai recall`), src/recall.ts
2. Env secret store and reserved names, src/secret-store.ts and src/env-reserved.ts
3. MCP config writer, src/mcp-reconcile.ts (pull entry src/pull.ts:4123-4125)
4. Skill exclusion, src/exclude.ts and LocalConfig.excludedSkills (src/types.ts:1085)
5. Owned-file removal, src/skill-owned-files.ts (removeOwnedFiles at :183)
6. Promotion publish status, src/maintenance/promotion-publish.ts (mark at :117; markPromoted in src/maintenance/promote.ts:223)
7. Scorer delivery refusal, src/scorers/cache.ts (refusal at :344-347)

Plus a short "Observations" list.

## Counts

- Citations (`src/...:N` form): 291 across 40 distinct source files.
- [not verified] tags: 28 (25 bullets in the seven "Not verified" lists, plus 3 inline tags).
- Document size: about 33.7 KB (limit 40 KB).
- Non-ASCII and CJK characters in the document: none.

## Verification notes

- The spec's anchor lines were checked: recall :239 (rankingScoreOf), :741 (formatResults), :840 (autoUpvote), :1094 (recall); secret-store :63 and :145; env-reserved :17; pull :4123 and :4125; mcp-reconcile :1010; skill-owned-files :183; promotion-publish :112-129 (the mark step is :117-141, and its marker write is at :128-129); scorers/cache :344-353 (the refusal is :344-347 and the override write is :350-351).
- Recall's scoring weights (3/2/1, domain and type multipliers, vote bonus) were read in src/utils/search-index.ts, not src/recall.ts, because `search()` lives there.
- Some citations are line ranges read from excerpts rather than checked line by line (for example src/recall.ts:1299-1313 and 1436-1470, and several ranges in src/mcp-reconcile.ts). Treat them as accurate to within a few lines.
- The scorer cache-drop finding (a refused scorer loses its cached copy at the end of the sync) comes from reading src/scorers/cache.ts:268-283 and :395-398. It was not exercised at runtime and is tagged [not verified at runtime].

## Modules not fully covered, and why

- Module 1 (Recall): `queryCodeKnowledge()`, `recordRecallQuality()`, `tokenize()` and the hook side of the recall log were not traced. Those are outside the ranking path the spec asked for.
- Module 2 (Secrets): how `env.sh` writes secret values was not traced beyond the warning call.
- Module 3 (MCP writer): the per-tool file paths (`resolveMcpTargets()`, src/mcp-reconcile.ts:646-745) and the `TOOLS` MCP entries in src/tools.ts were not read. This is the largest gap, because the spec asked how each tool's config is written.
- Module 5 (Owned-file removal): `allowsSkillDirectory()` and `gitTracks()` were not read.
- Module 6 (Promotion): `publishLearningsMaintenance()` and `writePromotion()` internals were not read.
- Module 7 (Scorers): `readScorer()`, `parseScorer()` and `loadCachedScorer()` were not read beyond their call sites.

No module was left out. Every module has a section, and each gap is listed in that module's "Not verified" block.

## Overlap with existing knowledge base

- /Users/blackened-blue/Desktop/codespaces/knowledge/14_Uncovered_Modules_Design.md mentions only one of these files (src/git-exclude.ts, in passing). No conflicting content.

## Observations for maintainers (recorded in the document, not fixed)

- Recall: recording is gated on `TEAMAI_RECALL_DISABLED` (src/recall.ts:1533), but the upvote is not (src/recall.ts:1558).
- Skill exclusion: the skill path honours `stepRole` (src/resource-namespaces.ts:46-48) and the MCP path does not (src/mcp-reconcile.ts:1363).
- Scorers: a refused scorer's cached copy is removed at the end of the sync (src/scorers/cache.ts:268-283, 395-396). The source comment does not say so.
- Source language: `grep -cP` finds CJK characters in src/recall.ts (3 lines), src/pull.ts (1 line) and src/utils/search-index.ts (28 lines). AGENTS.md says production code has no Chinese. These were reported, not changed.
