# teamai validation questions, run 212

Method: the candidate files were chosen by a fixed seed (`random.seed(212)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only.

Chosen files: `src/iwiki-dual.ts`, `src/review-branch.ts`, `src/builtin-agents.ts`, `src/skill-content.ts`, `src/recall-quality.ts`, `src/cache-cmd.ts`, `src/graph-aggregate.ts`, `src/push.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `buildDualContext`, and what does it build? |
| 2 | 1 (component responsibility) | Which module exports `RECALL_AGENT`, and what is it? |
| 3 | 1 (component responsibility) | Which module exports `cacheCmd`, and what does it manage? |
| 4 | 1 (component responsibility) | Which module exports `buildAggregatedGraph`, and what does it combine? |
| 5 | 2 (call relationships) | Which module calls `buildAggregatedGraph`? |
| 6 | 2 (call relationships) | Which command starts `cacheCmd`? |
| 7 | 3 (allowed or refused) | Can a team replace the shipped `teamai-recall` agent by giving its own agent the same name? |
| 8 | 4 (where data is stored) | Where does `SKILL_DIR_PLACEHOLDER` get replaced in a skill's text? |
| 9 | 4 (where data is stored) | Where does `buildDualContext` read the wiki pages from? |
| 10 | 5 (error or failure) | What does `buildAggregatedGraph` do when one repository's graph file is missing? |
| 11 | 6 (knowledge boundary) | How long does `teamai cache` take to clear a cache of 2 GB? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a team's replacement agent is used by every AI tool on the team? |
