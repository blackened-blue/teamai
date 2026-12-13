# teamai validation questions, run 216

Method: the candidate files were chosen by a fixed seed (`random.seed(216)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after the gap fixes for run 215.

Chosen files: `src/doctor-delivery.ts`, `src/score-drain.ts`, `src/default-folders.ts`, `src/skill-directory.ts`, `src/namespaced-entries.ts`, `src/mr-hint.ts`, `src/agy-hooks.ts`, `src/index.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `readGateChecks`, and what does it produce? |
| 2 | 1 (component responsibility) | Which module exports `DefaultFolders`, and what does it hold? |
| 3 | 1 (component responsibility) | Which module exports `describeSkillDirectoryBlock`, and what does it describe? |
| 4 | 1 (component responsibility) | Which module exports `entryFileAbsolutePath`, and what does it return? |
| 5 | 2 (call relationships) | Which module exports `stashMrHint`, and which module calls it? |
| 6 | 2 (call relationships) | Which module exports `reconcileAgyHooks`, and which module calls it? |
| 7 | 3 (allowed or refused) | Can `allowsSkillDirectory` allow a skill directory that a team's block rule forbids? |
| 8 | 4 (where data is stored) | Where does `agyHookFile` point? |
| 9 | 4 (where data is stored) | Where does `takePendingMrHint` read the pending hint from? |
| 10 | 5 (error or failure) | What does `reportCommandError` do with an error it cannot classify? |
| 11 | 6 (knowledge boundary) | How long does `teamai doctor` take to run with 200 tools installed? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a skill directory block is honoured by every AI tool? |
