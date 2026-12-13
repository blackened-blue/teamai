# teamai validation questions, run 135

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | In `src/known-agents.ts`, what does `normalizeAgentList` return for the input `['claude, ', 'codex,claude', 'bogus']`, and does it check the ids against any agent registry? |
| 2 | 1 (component responsibility) | In `src/known-agents.ts`, what does `getEffectiveAgents` do with a team `toolPaths` entry that has no `skills` key, and what changes for an entry whose id is already a built-in agent? |
| 3 | 1 (component responsibility) | In `src/tool-home.ts`, which candidate homes does `toolHomesAcrossProfiles` return for `'hermes'`, and how does it handle two candidate paths that resolve to the same real directory? |
| 4 | 2 (call relationships) | In `src/known-agents.ts`, for a custom agent defined only in a team's `toolPaths` (its id is not a shipped tool), how does `detectInstalledAgents` choose `absoluteSkillsPath` under user scope, and which existence check decides `installed`? |
| 5 | 2 (call relationships) | Which code path calls `rememberToolHome` in `src/tool-home.ts`, and under what conditions does the tool-homes history gain an entry? |
| 6 | 3 (allowed or refused) | Does `parseToolHomes` in `src/tool-home.ts` accept a `tool-homes.json` record whose value is the relative directory `relative/dir`? If not, what `kind` does it return? |
| 7 | 3 (allowed or refused) | When `teamai init --self --agent <id>` is run with an id that is not a shipped tool, not in the built-in agent list, and not in the team's `toolPaths`, is the run refused, and with what exit status? |
| 8 | 4 (where data is stored) | Where is the record of tool homes that a later `teamai init` replaced kept, and is that file scoped per workspace or per machine? |
| 9 | 4 (where data is stored) | Where is the team role that each workflow copy runs with recorded, and why does teamai keep it out of `state.json`? |
| 10 | 5 (error or failure) | `reloadToolHomesHistory` in `src/tool-home.ts` reads a history file in which one tool's list contains a relative path while the other entries are valid. What does it return, and what happens to the valid entries? |
| 11 | 5 (error or failure) | In `src/dashboard/distribution.ts`, `previewDistribution` is given a body whose candidate selection makes what pull delivers unresolvable. What HTTP status and what message does it throw? |
| 12 | 6 (knowledge boundary) | On a macOS machine with 40 Hermes profiles on an external disk, how many milliseconds does `toolHomesAcrossProfiles('hermes')` take to return, measured from a cold process? |
