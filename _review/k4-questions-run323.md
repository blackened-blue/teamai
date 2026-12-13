# teamai validation questions, run 323

Method: the candidate files were chosen with `random.Random(323).sample(files, 8)` over the 216 non-test files in `src/*.ts`, sorted with Python `sorted()`, before any knowledge-base text was read. The population count is 216. Seeds 321, 322 and 323 reproduce the eight files of runs 321, 322 and 323. The questions were written by a fresh `claude -p` process started outside the knowledge base, with read access only to the eight chosen files and grep within `src/` for callers. It did not read the knowledge base. The answer key was not given to the answering agent.

Chosen files: `src/builtin-skills.ts`, `src/codebase-wiki-lint.ts`, `src/command-shell.ts`, `src/hermes-hooks.ts`, `src/pull.ts`, `src/roles-cmd.ts`, `src/skill-use.ts`, `src/stats.ts`.

| No. | Type | Question |
| --- | --- | --- |
| 1 | 1 (component responsibility) | Which module exports `deployBuiltinSkills`, and what does it do? |
| 2 | 1 (component responsibility) | Which module exports `checkoutKey`, and what does it do? |
| 3 | 1 (component responsibility) | Which module exports `formatWikiLintReport`, and what does it do? |
| 4 | 1 (component responsibility) | Which module exports `injectHermesHooks`, and what does it do? |
| 5 | 2 (call relationships) | Which modules call `commandShell`, other than its own file? |
| 6 | 2 (call relationships) | Which module calls `showStats`, other than its own file? |
| 7 | 3 (allowed or refused) | For which session ids does `claimSessionId` return undefined, and what does it return for every other id? |
| 8 | 4 (where data is stored) | Where is `PACKAGED_SKILL_FILES` defined, and what does it hold? |
| 9 | 5 (error or failure) | What does `lastInstructionsSection` return when the Hermes agent log holds no line for teamai's instructions section? |
| 10 | 5 (error or failure) | What does `keptStubLine` return when the destination directory has no `SKILL.md`? |
| 11 | 6 (knowledge boundary) | Will Hermes render teamai's instructions section for a project whose section is 3,900 characters long, when other plugins' sections already fill the shared budget? |
| 12 | 6 (knowledge boundary) | How long will `lintTeamwiki` take to run on a teamwiki whose `graph-index.json` holds 200,000 nodes? |
