# teamai validation questions, run 225

Method: the candidate files were chosen by a fixed seed (`random.seed(225)`) over the non-test files in `src/`, before any knowledge-base text was read. The first export of each chosen file was used. The questions were written from export and file names only. This is a fresh confirmation round after the gap fixes for run 224.

Chosen files: `src/skill-command.ts`, `src/enrich-with-ai.ts`, `src/default-driver.ts`, `src/source.ts`, `src/shared-instruction-source.ts`, `src/review-branch.ts`, `src/command-shell.ts`, `src/default-scorers.ts`.

| No. | Type | Question |
|---|---|---|
| 1 | 1 (component responsibility) | Which module exports `installSkillZip`, and what does it install? |
| 2 | 1 (component responsibility) | Which module exports `groupFactsByModule`, and what does it group? |
| 3 | 1 (component responsibility) | Which module exports `resolveDefaultDriver`, and what does it resolve? |
| 4 | 1 (component responsibility) | Which module exports `sourceAddHttp`, and what does it add? |
| 5 | 2 (call relationships) | Which module calls `materializeRef`? |
| 6 | 2 (call relationships) | Which module calls `commandShell`, other than its own file? |
| 7 | 3 (allowed or refused) | Can `sourceRemove` remove a source that is still installed? |
| 8 | 4 (where data is stored) | Where does `getSourceManifestPath` point? |
| 9 | 4 (where data is stored) | Where does `SHARED_INSTRUCTION_PREFERRED_DIR` point? |
| 10 | 5 (error or failure) | What does `materializeRef` do when the branch cannot be fetched? |
| 11 | 6 (knowledge boundary) | How long does `teamai skill install` take for a 200 MB zip? |
| 12 | 6 (knowledge boundary) | Does the repository alone prove that a shared instruction file is read by every AI tool? |
