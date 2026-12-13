# teamai validation questions, run 214

Method: the candidate files were chosen by a fixed seed (`random.seed(214)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh round after the gap fixes, run to confirm the stop-rule result.

Chosen files: `src/pi-hooks.ts`, `src/source.ts`, `src/import-local.ts`, `src/lint-resource-graph.ts`, `src/graph-aggregate.ts`, `src/score-drain.ts`, `src/projects.ts`, `src/tool-instances.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `PI_HOOK_FILE`, and what is it? |
| 2 | 1 (component responsibility) | Which module exports `ImportLearnings`, and what does it import? |
| 3 | 1 (component responsibility) | Which module exports `Drain`, and what does it drain? |
| 4 | 1 (component responsibility) | Which module exports `scopeGlobalGraph`, and what does it scope? |
| 5 | 2 (call relationships) | Which module, other than its own file, calls `memberScopeGraphs`? |
| 6 | 2 (call relationships) | Which module calls `validateProjectsManifest`? |
| 7 | 3 (allowed or refused) | Can `removePiHooks` remove a Pi hook that teamai did not write? |
| 8 | 4 (where data is stored) | Where does `personalToolsDir` point? |
| 9 | 4 (where data is stored) | Where does `resolvePiProjectExtensionsDir` put the project extensions? |
| 10 | 5 (error or failure) | What does `Drain` do when a scorer fails? |
| 11 | 6 (knowledge boundary) | How long does `teamai import local` take for 1,000 learnings? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that Pi loads the injected hook on its next session? |
